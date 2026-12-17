cmake_minimum_required(VERSION 3.25)
project(TrekHost LANGUAGES C CXX)

option(TREK_HOST_TESTS "Build native HOST tests" OFF)
option(TREK_HOST_F11_READS "Compose the private read-only F11 queries in HOST" ON)

# Start from the certified F05 composition. Only the HOST-owned bridge
# translation unit may opt into the F11 read vocabulary below.
set(host_core_sha "76a7b7b485616d8c4994f384a90f123bf333591d")
file(READ "${CMAKE_CURRENT_SOURCE_DIR}/../f05/core-revision.txt" f05_core_sha)
string(STRIP "${f05_core_sha}" f05_core_sha)
if(NOT f05_core_sha STREQUAL host_core_sha)
  message(FATAL_ERROR "H02 requires its reviewed F05 Core revision: ${host_core_sha}")
endif()

if(F11_ENABLE_PROMOTIONS OR TARGET TrekF11TrialHost OR TARGET TrekF04Bridge
   OR F11_NATIVE_TEST_HOST OR F11_HOST_READ_ONLY)
  message(FATAL_ERROR "H02 requires a standalone F05 composition without F11 targets or a preexisting bridge")
endif()
if(NOT CORERPG_SOURCE_DIR OR NOT IS_DIRECTORY "${CORERPG_SOURCE_DIR}")
  message(FATAL_ERROR "Set CORERPG_SOURCE_DIR to the exact clean CoreRPG checkout")
endif()
find_package(Git REQUIRED)
execute_process(
  COMMAND "${GIT_EXECUTABLE}" -C "${CORERPG_SOURCE_DIR}" rev-parse HEAD
  OUTPUT_VARIABLE core_head OUTPUT_STRIP_TRAILING_WHITESPACE COMMAND_ERROR_IS_FATAL ANY)
execute_process(
  COMMAND "${GIT_EXECUTABLE}" -C "${CORERPG_SOURCE_DIR}" status --porcelain --untracked-files=all
  OUTPUT_VARIABLE core_dirty OUTPUT_STRIP_TRAILING_WHITESPACE COMMAND_ERROR_IS_FATAL ANY)
if(NOT core_head STREQUAL host_core_sha OR NOT core_dirty STREQUAL "")
  message(FATAL_ERROR "H02 requires a clean Core checkout at ${host_core_sha} (found ${core_head})")
endif()

find_package(Threads REQUIRED)
if(TREK_HOST_TESTS)
  enable_testing()
  add_subdirectory(../f05 f05)
else()
  add_subdirectory(../f05 f05 EXCLUDE_FROM_ALL)
endif()

get_target_property(bridge_definitions TrekF04Bridge COMPILE_DEFINITIONS)
if(NOT F05_ENABLE_ORDERS OR NOT F04_ENABLE_HISTORY OR TARGET TrekF11TrialHost
   OR bridge_definitions MATCHES "(F11_ENABLE_PROMOTIONS|F11_NATIVE_TEST_HOST|F11_HOST_READ_ONLY)")
  message(FATAL_ERROR "Unexpected H02 bridge flags or F11 trial target")
endif()
if(NOT TREK_HOST_TESTS)
  # Keep the inherited F04 history diagnostics only in test compositions.
  list(REMOVE_ITEM bridge_definitions F04_HISTORY_TESTING=1)
  set_property(TARGET TrekF04Bridge PROPERTY COMPILE_DEFINITIONS "${bridge_definitions}")
endif()
message(STATUS "H02 Core ${core_head}, TrekF04Bridge flags: ${bridge_definitions}")

# Extend the existing product adapter without editing historical source contracts.
# This replaces its sole translation unit; it does not compile another bridge or Core.
get_target_property(host_bridge_sources TrekF04Bridge SOURCES)
if(NOT host_bridge_sources STREQUAL "src/f04_bridge.cpp")
  message(FATAL_ERROR "Review unexpected bridge sources before composing H04")
endif()
set_property(TARGET TrekF04Bridge PROPERTY SOURCES "${CMAKE_CURRENT_SOURCE_DIR}/../f04/src/f04_host_bridge.cpp")


set(host_sources src/session_owner.cpp src/native_session.cpp src/slot_store.cpp
  $<TARGET_OBJECTS:host_navigation>)
set(host_adapter_sources src/f04_session_bridge.cpp src/gateway_bridge.cpp)
if(TREK_HOST_F11_READS)
  set(f11_api "${CMAKE_CURRENT_SOURCE_DIR}/../f11/include")
  set(f11_reader "${CMAKE_CURRENT_SOURCE_DIR}/../f11_host")
  target_compile_definitions(TrekF04Bridge PRIVATE F11_HOST_READ_ONLY=1)
  target_include_directories(TrekF04Bridge PRIVATE "${f11_api}" "${CMAKE_CURRENT_SOURCE_DIR}/../f11/src")
  # Reuse only the reader translation unit. The standalone F11 CMake project
  # separately builds a trial issuer and is never entered by this graph.
  list(APPEND host_adapter_sources "${f11_reader}/src/f11_host_reader.cpp")
  set_property(SOURCE src/f04_session_bridge.cpp "${f11_reader}/src/f11_host_reader.cpp"
    APPEND PROPERTY INCLUDE_DIRECTORIES "${f11_api};${f11_reader}/include")
  set_property(SOURCE src/f04_session_bridge.cpp "${f11_reader}/src/f11_host_reader.cpp"
    APPEND PROPERTY COMPILE_DEFINITIONS F11_HOST_READ_ONLY=1)
endif()
file(GENERATE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/host-bridge-definitions-$<CONFIG>.txt"
  CONTENT "$<JOIN:$<TARGET_PROPERTY:TrekF04Bridge,COMPILE_DEFINITIONS>,
>
")
find_package(Python3 REQUIRED COMPONENTS Interpreter)
get_filename_component(star_trek_root "${CMAKE_CURRENT_SOURCE_DIR}/../../.." ABSOLUTE)
set(nav_chart_dir "${CMAKE_CURRENT_BINARY_DIR}/generated/navigation")
set(nav_chart_header "${nav_chart_dir}/nav_chart_data.h")
set(nav_bridge_copy "${nav_chart_dir}/f04_navigation_bridge.inc")
set(f04_source_dir "${CMAKE_CURRENT_SOURCE_DIR}/../f04/src")
add_custom_command(OUTPUT "${nav_bridge_copy}"
  COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/src/navigation/compose_f04_bridge.py"
    "${GIT_EXECUTABLE}" "${f04_source_dir}/f04_bridge.cpp"
    "${CMAKE_CURRENT_SOURCE_DIR}/src/navigation/f04_host_navigation.patch" "${nav_bridge_copy}"
  DEPENDS src/navigation/compose_f04_bridge.py src/navigation/f04_host_navigation.patch
    "${f04_source_dir}/f04_bridge.cpp"
  VERBATIM)
set(nav_authoring "${star_trek_root}/sistemas/gameplay/navigation")
add_custom_command(OUTPUT "${nav_chart_header}"
  COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/src/navigation/embed_chart.py"
    "${star_trek_root}" "${nav_chart_header}"
  DEPENDS src/navigation/embed_chart.py
    "${nav_authoring}/anchor_route_graph.json"
    "${nav_authoring}/initial_reference_distance_edges.json"
    "${nav_authoring}/route_cost_model.json"
    "${star_trek_root}/mundo/lore/astrography/systems/anchor_locations.json"
  VERBATIM)
add_custom_target(host_nav_chart DEPENDS "${nav_chart_header}")
add_custom_target(host_nav_bridge DEPENDS "${nav_bridge_copy}")
add_dependencies(TrekF04Bridge host_nav_bridge)
add_dependencies(TrekF04Bridge host_nav_chart)
add_library(host_navigation OBJECT src/navigation/route_solver.cpp)
add_dependencies(host_navigation host_nav_chart)
target_compile_features(host_navigation PRIVATE cxx_std_20)
target_include_directories(host_navigation PRIVATE include "${nav_chart_dir}")
set_target_properties(host_navigation PROPERTIES POSITION_INDEPENDENT_CODE ON
  CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN YES)
target_include_directories(TrekF04Bridge PRIVATE "${nav_chart_dir}" "${f04_source_dir}"
  "${CMAKE_CURRENT_SOURCE_DIR}/include")
if(TREK_HOST_TESTS)
  target_compile_definitions(TrekF04Bridge PRIVATE F04_HOST_NAVIGATION_TESTING)
endif()

set(f10_authoring "${star_trek_root}/sistemas/gameplay")
file(GLOB f10_species_profiles CONFIGURE_DEPENDS "${f10_authoring}/species/profiles/*_v0.1.json")
set(f10_rules_dir "${CMAKE_CURRENT_BINARY_DIR}/generated/f10")
set(f10_rules_header "${f10_rules_dir}/biography_rules_data.h")
add_custom_command(OUTPUT "${f10_rules_header}"
  COMMAND "${CMAKE_COMMAND}" -E make_directory "${f10_rules_dir}"
  COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/src/f10/embed_biography_rules.py"
    "${star_trek_root}" "${f10_rules_header}"
  DEPENDS src/f10/embed_biography_rules.py ${f10_species_profiles}
    "${f10_authoring}/character_creation/character_creation_contract_v1_0.json"
    "${f10_authoring}/character_creation/f10_biography_validation_interface_v0.1.json"
    "${f10_authoring}/character_creation/f10_biography_evidence_semantic_boundary_v0.1.json"
    "${f10_authoring}/character_creation/f10_initial_player_rules_v0.1.json"
    "${f10_authoring}/character_creation/f10_initial_background_policy_v0.1.json"
    "${f10_authoring}/character_creation/f10_species_maturity_policy_v0.1.json"
    "${f10_authoring}/character_creation/f10_openai_semantic_policy_v0.1.json"
    "${f10_authoring}/character_creation/biography_validation_rules.md"
    "${f10_authoring}/character_creation/prior_activity_model.json"
    "${f10_authoring}/character_creation/player_profile_contract.json"
    "${f10_authoring}/careers/academy_path/f10_host_candidate_factory_contract_v0.1.json"
    "${f10_authoring}/organizations/character_affiliation_citizenship_contract.json"
    "${f10_authoring}/species/species_biology_contract.json"
    "${f10_authoring}/ship_operations/era_technology_matrix.json"
  VERBATIM)
add_custom_target(host_f10_rules DEPENDS "${f10_rules_header}")
set(f10_sources src/f10/biography_validation.cpp src/f10/openai_biography.cpp)

# F10 v2 has its own reviewed authoring inputs and runtime validation policy.
set(f10_fixed_header "${f10_rules_dir}/fixed_candidate_data.h")
add_custom_command(OUTPUT "${f10_fixed_header}"
  COMMAND "${CMAKE_COMMAND}" -E make_directory "${f10_rules_dir}"
  COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/src/f10/embed_fixed_candidate.py"
    "${star_trek_root}" "${f10_fixed_header}"
  DEPENDS src/f10/embed_fixed_candidate.py
    "${f10_authoring}/careers/academy_path/f10_fixed_candidate_factory_contract_v2.json"
    "${f10_authoring}/character_creation/s04_fixed_protagonist_contract_v2.json"
    "${f10_authoring}/character_creation/s04_protagonist_biography_v1.json"
  VERBATIM)
add_custom_target(host_f10_fixed_data DEPENDS "${f10_fixed_header}")

add_library(host_academy_core STATIC src/f10/academy_campaign.cpp)
add_dependencies(host_academy_core host_f10_fixed_data)
target_include_directories(host_academy_core PRIVATE include "${f10_rules_dir}")
target_link_libraries(host_academy_core PUBLIC CoreRPG::CoreRPG PRIVATE jsoncons)
set_target_properties(host_academy_core PROPERTIES
  POSITION_INDEPENDENT_CODE ON CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN YES)
if(MSVC)
  target_compile_options(host_academy_core PRIVATE /utf-8)
endif()

add_library(TrekHost SHARED ${host_sources} ${host_adapter_sources} src/host_abi.cpp
  ${f10_sources})
add_dependencies(TrekHost host_f10_rules)
target_compile_features(TrekHost PUBLIC cxx_std_20)
target_compile_definitions(TrekHost PRIVATE TREK_HOST_BUILD TREK_HOST_CORE_SHA="${host_core_sha}")
target_include_directories(TrekHost PUBLIC include PRIVATE "${f10_rules_dir}")
target_link_libraries(TrekHost PRIVATE TrekF04Bridge Threads::Threads host_academy_core jsoncons)
# The validator reuses Core's pure SHA-256 implementation. Keep archive
# symbols from the static Core library outside the shared HOST interface.
target_link_options(TrekHost PRIVATE "$<$<PLATFORM_ID:Linux>:LINKER:--exclude-libs,libCoreRPG.a>")
set_target_properties(TrekHost PROPERTIES
  CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN YES WINDOWS_EXPORT_ALL_SYMBOLS NO)
# Both DLLs live beside the native consumer on Windows.
set_target_properties(TrekHost PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")

if(TREK_HOST_TESTS)
  # Source-free, deterministic H08-P02 queue/ack invariants.
  add_executable(host_event_delivery_unit_tests tests/event_delivery_unit_tests.cpp)
  target_compile_features(host_event_delivery_unit_tests PRIVATE cxx_std_20)
  target_include_directories(host_event_delivery_unit_tests PRIVATE src include)
  foreach(case IN ITEMS causal invalid_gap wrong_order empty_more invalid_ack bounded invalidate read_only)
    add_test(NAME host.event.unit.${case} COMMAND host_event_delivery_unit_tests ${case})
    set_tests_properties(host.event.unit.${case} PROPERTIES TIMEOUT 15 LABELS "h08-p02;unit")
  endforeach()
endif()

if(TREK_HOST_TESTS)
  # H08-P04 pure Spanish presentation rules, without any Core or F11 runtime.
  add_executable(host_notification_projection_unit_tests
    tests/notification_projection_unit_tests.cpp)
  target_compile_features(host_notification_projection_unit_tests PRIVATE cxx_std_20)
  target_include_directories(host_notification_projection_unit_tests PRIVATE
    src include ../f04/include ../f05/include)
  foreach(case IN ITEMS states unknown foreign malformed metadata idempotent
      private access_denied resync untrusted)
    add_test(NAME host.notification.unit.${case}
      COMMAND host_notification_projection_unit_tests ${case})
    set_tests_properties(host.notification.unit.${case} PROPERTIES TIMEOUT 15
      LABELS "h08-p04;unit;presentation")
  endforeach()
endif()

if(TREK_HOST_TESTS)
  add_executable(host_native_tests tests/native_tests.cpp tests/player_native_tests.cpp)
  target_include_directories(host_native_tests PRIVATE src)
  target_link_libraries(host_native_tests PRIVATE TrekHost TrekF04Bridge Threads::Threads ${CMAKE_DL_LIBS})
  target_compile_definitions(host_native_tests PRIVATE TREK_HOST_CORE_SHA="${host_core_sha}")
  set_target_properties(host_native_tests PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  foreach(case IN ITEMS hc01_open hc02_open_failure hc03_duplicate hc04_double_close
      hc05_thread_boundary reopen exclusive shutdown product_boundary)
    add_test(NAME host.native.${case} COMMAND host_native_tests ${case})
    set_tests_properties(host.native.${case} PROPERTIES TIMEOUT 30 LABELS "h02;native")
  endforeach()
  foreach(case IN ITEMS hi01_first_bind hi02_unbound hi03_client_boundary hi04_replay
      hi05_conflict hi06_foreign_campaign hi07_expired hi08_concurrent hi10_stale
      hi11_invalid_person hi12_revision hi13_reopen hi19_validation)
    add_test(NAME host.native.${case} COMMAND host_native_tests ${case})
    set_tests_properties(host.native.${case} PROPERTIES TIMEOUT 30 LABELS "h03;native")
  endforeach()

  # A separate executable replaces only the private bridge bindings to force
  # lifecycle failures. The product library and real bridge are not linked.
  add_executable(host_fault_tests tests/fault_tests.cpp tests/gateway_fault_bridge.cpp
    tests/navigation_fault_bridge.cpp ${host_sources})
  target_compile_features(host_fault_tests PRIVATE cxx_std_20)
  target_include_directories(host_fault_tests PRIVATE src include ../f04/include ../f05/include)
  target_compile_definitions(host_fault_tests PRIVATE TREK_HOST_STATIC_TEST TREK_HOST_CORE_SHA="${host_core_sha}")
  target_link_libraries(host_fault_tests PRIVATE Threads::Threads host_academy_core)
  foreach(case IN ITEMS initialization hc06_incompatible_states pending failed_destroy failed_active_probe shutdown_retry)
    add_test(NAME host.fault.${case} COMMAND host_fault_tests ${case})
    set_tests_properties(host.fault.${case} PROPERTIES TIMEOUT 30 LABELS "h02;fault-injection")
  endforeach()
  foreach(case IN ITEMS hi09_close_during_bind hi11_bind_failure hi19_incompatible_core_binding)
    add_test(NAME host.fault.${case} COMMAND host_fault_tests ${case})
    set_tests_properties(host.fault.${case} PROPERTIES TIMEOUT 30 LABELS "h03;fault-injection")
  endforeach()
endif()

if(TREK_HOST_TESTS)
  # Real bridge and product sources; failpoints exist only in this separate test executable.
  add_executable(host_persistence_tests tests/persistence_tests.cpp ${host_sources} ${host_adapter_sources})
  target_compile_features(host_persistence_tests PRIVATE cxx_std_20)
  target_include_directories(host_persistence_tests PRIVATE src include)
  target_compile_definitions(host_persistence_tests PRIVATE TREK_HOST_STATIC_TEST TREK_HOST_PERSISTENCE_TESTING TREK_HOST_CORE_SHA="${host_core_sha}")
  target_link_libraries(host_persistence_tests PRIVATE TrekF04Bridge Threads::Threads host_academy_core)
  set_target_properties(host_persistence_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  foreach(case IN ITEMS roundtrip reader history_rng paths failures io queue double late renewal_failure busy save_close load_close manifest incompatible
      identity import truncated altered incomplete absent_binding wrong_binding foreign_core)
    add_test(NAME host.persistence.${case} COMMAND host_persistence_tests ${case} "${CMAKE_CURRENT_BINARY_DIR}/persistence/${case}")
    set_tests_properties(host.persistence.${case} PROPERTIES TIMEOUT 45 LABELS "h04;native")
  endforeach()
  add_test(NAME host.persistence.process COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/persistence_process.py"
    "$<TARGET_FILE:host_persistence_tests>" "${CMAKE_CURRENT_BINARY_DIR}/persistence/process")
  set_tests_properties(host.persistence.process PROPERTIES TIMEOUT 240 LABELS "h04;process;fault-injection")
endif()

if(TREK_HOST_TESTS)
  add_executable(host_biography_tests tests/biography_tests.cpp ${f10_sources})
  add_dependencies(host_biography_tests host_f10_rules)
  target_include_directories(host_biography_tests PRIVATE src "${f10_rules_dir}")
  target_link_libraries(host_biography_tests PRIVATE CoreRPG::CoreRPG jsoncons)
  target_compile_definitions(host_biography_tests PRIVATE TREK_F10_BIOGRAPHY_TESTING)
  foreach(case IN ITEMS production fields species playable_age maturity_dates restricted_species
      chronology evidence context malformed conjunction review
      stale evidence_stale registered_sources evidence_conflicts evidence_policy
      personal_background background_boundaries background_provenance failure privacy)
    add_test(NAME host.biography.${case} COMMAND host_biography_tests ${case})
    set_tests_properties(host.biography.${case} PROPERTIES TIMEOUT 20 LABELS "f10;h06-p06-a;native")
  endforeach()
  add_test(NAME host.biography.rules_generation
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/biography_rules_generation.py"
      "${star_trek_root}")
  set_tests_properties(host.biography.rules_generation PROPERTIES TIMEOUT 30 LABELS "f10;h06-p06-a")
endif()

if(TREK_HOST_TESTS)
  # Same product sources/real bridge; privileged fixture access is compiled only here.
  add_executable(host_m0_tests tests/m0_tests.cpp ${host_sources} ${host_adapter_sources})
  target_compile_features(host_m0_tests PRIVATE cxx_std_20)
  target_include_directories(host_m0_tests PRIVATE src tests include)
  target_compile_definitions(host_m0_tests PRIVATE TREK_HOST_STATIC_TEST TREK_HOST_GATEWAY_TESTING TREK_HOST_PERSISTENCE_TESTING TREK_HOST_CORE_SHA="${host_core_sha}")
  target_link_libraries(host_m0_tests PRIVATE TrekF04Bridge host_academy_core Threads::Threads)
  set_target_properties(host_m0_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  foreach(case IN ITEMS bound readonly submit execute replay conflict stale unbound resolving scope authority recipient unsupported
      expired saving loading save_order close_order unknown observer institutional recover pending cancel concurrent)
    add_test(NAME host.m0.${case} COMMAND host_m0_tests ${case} "${CMAKE_CURRENT_BINARY_DIR}/m0/${case}")
    set_tests_properties(host.m0.${case} PROPERTIES TIMEOUT 120 LABELS "h05;native")
  endforeach()
  # H08-P02 reads genuine F05 events through the existing M0 product composition.
  # These are additional cases; existing M0/historical test names are untouched.
  foreach(case IN ITEMS he01_delivery he02_incremental he03_dedup he04_unbound
      he05_foreign he06_restore he07_close he08_capacity he09_errors
      he10_readonly he11_causality he12_parallel he13_generation)
    add_test(NAME host.event.${case}
      COMMAND host_m0_tests ${case} "${CMAKE_CURRENT_BINARY_DIR}/h08/${case}")
    set_tests_properties(host.event.${case} PROPERTIES TIMEOUT 120 LABELS "h08-p02;native;f05")
  endforeach()
  # H08-P03: the existing real Core/F05 M0 executable drives the only
  # campaign timeline. No automatic scheduler or wall-clock acceleration.
  foreach(case IN ITEMS hk01_basic hk02_partial hk03_stale hk04_replay hk05_conflict
      hk06_unbound hk07_limits hk08_restore hk09_concurrent hk10_close
      hk11_events hk12_partial_replay hk13_worker hk14_queued_close hk15_same_tick)
    add_test(NAME host.clock.${case} COMMAND host_m0_tests ${case}
      "${CMAKE_CURRENT_BINARY_DIR}/h08-clock/${case}")
    set_tests_properties(host.clock.${case} PROPERTIES TIMEOUT 120 LABELS "h08-p03;native;core-clock")
  endforeach()
  # H08-P04 authenticated notification projections, using the F05/Core M0 fixture.
  foreach(case IN ITEMS hn01_statuses hn02_incremental hn03_repoll
      hn04_restore hn05_close hn06_foreign hn07_unbound hn08_unknown_token
      hn09_partial_ack hn10_clock hn11_generation hn12_same_stream
      hn13_double_observer hn14_ack_no_core)
    add_test(NAME host.notification.${case} COMMAND host_m0_tests ${case}
      "${CMAKE_CURRENT_BINARY_DIR}/h08-notification/${case}")
    set_tests_properties(host.notification.${case} PROPERTIES TIMEOUT 120
      LABELS "h08-p04;native;f05;presentation")
  endforeach()
  add_test(NAME host.m0.process COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/m0_process.py"
    "$<TARGET_FILE:host_m0_tests>" "${CMAKE_CURRENT_BINARY_DIR}/m0/process")
  set_tests_properties(host.m0.process PROPERTIES TIMEOUT 240 LABELS "h05;process")
endif()

# H07-P02: separate native admission regressions. Keep H05/M0 tests and
# their historical oracles untouched; the production HOST has no F11 issuer.
if(TREK_HOST_TESTS)
  add_executable(host_h07_admission_tests tests/h07_p02_admission_tests.cpp
    ${host_sources} ${host_adapter_sources})
  target_compile_features(host_h07_admission_tests PRIVATE cxx_std_20)
  target_include_directories(host_h07_admission_tests PRIVATE src tests include)
  target_compile_definitions(host_h07_admission_tests PRIVATE
    TREK_HOST_STATIC_TEST TREK_HOST_GATEWAY_TESTING TREK_HOST_CORE_SHA="${host_core_sha}")
  target_link_libraries(host_h07_admission_tests PRIVATE TrekF04Bridge host_academy_core Threads::Threads)
  set_target_properties(host_h07_admission_tests PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  if(MSVC)
    target_compile_options(host_h07_admission_tests PRIVATE /utf-8)
  endif()
  foreach(h07_case IN ITEMS unbound repeated expired restore closed)
    add_test(NAME host.h07.p02.${h07_case} COMMAND host_h07_admission_tests
      ${h07_case} "${CMAKE_CURRENT_BINARY_DIR}/h07/p02/${h07_case}")
    set_tests_properties(host.h07.p02.${h07_case} PROPERTIES
      TIMEOUT 120 LABELS "h07;p02;native;fail-closed")
  endforeach()
endif()

# The test executable links the read-only product bridge. Confirmed facts are
# provided by f11.process_save from a separate build and process.
if(TREK_HOST_TESTS)
  set(TREK_HOST_H07_TEST_ROOT "${CMAKE_CURRENT_BINARY_DIR}/h07/p03" CACHE PATH
    "Isolated H07 test storage; choose a short absolute path on Windows")
  add_executable(host_h07_query_tests tests/h07_p03_queries.cpp ${host_sources} ${host_adapter_sources})
  target_compile_features(host_h07_query_tests PRIVATE cxx_std_20)
  target_include_directories(host_h07_query_tests PRIVATE src tests include)
  target_compile_definitions(host_h07_query_tests PRIVATE
    TREK_HOST_STATIC_TEST TREK_HOST_GATEWAY_TESTING TREK_HOST_PERSISTENCE_TESTING
    TREK_HOST_CORE_SHA="${host_core_sha}")
  target_link_libraries(host_h07_query_tests PRIVATE TrekF04Bridge host_academy_core Threads::Threads)
  set_target_properties(host_h07_query_tests PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  if(MSVC)
    target_compile_options(host_h07_query_tests PRIVATE /utf-8)
  endif()
  set(h07_query_cases capability academy)
  if(TREK_HOST_F11_READS)
    target_include_directories(host_h07_query_tests PRIVATE "${f11_api}")
    target_compile_definitions(host_h07_query_tests PRIVATE F11_HOST_READ_ONLY=1)
    list(APPEND h07_query_cases career promotion uncommissioned foreign scope closed repeated save restore import)
  endif()
  foreach(h07_case IN LISTS h07_query_cases)
    add_test(NAME host.h07.p03.${h07_case} COMMAND host_h07_query_tests
      ${h07_case} "${TREK_HOST_H07_TEST_ROOT}")
    set_tests_properties(host.h07.p03.${h07_case} PROPERTIES TIMEOUT 120 LABELS "h07;p03;native")
  endforeach()
  if(TREK_HOST_F11_READS)
    set_tests_properties(host.h07.p03.save PROPERTIES FIXTURES_SETUP host_h07_saved_career)
    set_tests_properties(host.h07.p03.restore host.h07.p03.import PROPERTIES FIXTURES_REQUIRED host_h07_saved_career)
  endif()
endif()

if(TREK_HOST_TESTS)
  add_executable(host_institutional_abi_tests tests/institutional_abi_tests.c)
  set_target_properties(host_institutional_abi_tests PROPERTIES C_STANDARD 11 C_STANDARD_REQUIRED YES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  target_link_libraries(host_institutional_abi_tests PRIVATE TrekHost)
  if(TREK_HOST_F11_READS)
    add_test(NAME host.h07.p05.abi COMMAND host_institutional_abi_tests "${TREK_HOST_H07_TEST_ROOT}")
    set_tests_properties(host.h07.p03.restore host.h07.p03.import host.h07.p05.abi PROPERTIES RESOURCE_LOCK h07_saved_storage)
    set_tests_properties(host.h07.p05.abi PROPERTIES FIXTURES_REQUIRED host_h07_saved_career TIMEOUT 120 LABELS "h07;p05;abi")
  endif()

  add_executable(host_abi_tests tests/host_abi_tests.c)
  add_executable(host_academy_abi_tests tests/academy_abi_tests.c)
  set_target_properties(host_academy_abi_tests PROPERTIES C_STANDARD 11 C_STANDARD_REQUIRED YES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  target_link_libraries(host_academy_abi_tests PRIVATE TrekHost)
  add_test(NAME host.academy.abi_lifecycle COMMAND host_academy_abi_tests)
  set_tests_properties(host.academy.abi_lifecycle PROPERTIES TIMEOUT 90 LABELS "h06;ia03c02;c-abi")
  set_target_properties(host_abi_tests PROPERTIES C_STANDARD 11 C_STANDARD_REQUIRED YES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  target_link_libraries(host_abi_tests PRIVATE TrekHost)
  add_test(NAME host.abi.lifecycle COMMAND host_abi_tests)
  add_test(NAME host.abi.roundtrip COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/abi_fixture.py"
    "$<TARGET_FILE:host_m0_tests>" "$<TARGET_FILE:host_abi_tests>" "${CMAKE_CURRENT_BINARY_DIR}/abi")
  set_tests_properties(host.abi.lifecycle PROPERTIES TIMEOUT 45 LABELS "h06;native")
  add_test(NAME host.abi.unsupported_academy_open COMMAND host_abi_tests unsupported_academy_open)
  set_tests_properties(host.abi.unsupported_academy_open PROPERTIES TIMEOUT 45 LABELS "h06-p06;native")
  set_tests_properties(host.abi.roundtrip PROPERTIES TIMEOUT 135 LABELS "h06;native;fixture")
endif()

if(TREK_HOST_TESTS)
  # F10/P06 feasibility only. The fixture has no product BIO review or HOST admission path.
  add_executable(host_academy_feasibility_tests tests/academy_core_feasibility.cpp)
  target_link_libraries(host_academy_feasibility_tests PRIVATE CoreRPG::CoreRPG)
  add_test(NAME host.academy.core_feasibility
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/academy_core_feasibility.py"
      "$<TARGET_FILE:host_academy_feasibility_tests>" "${CMAKE_CURRENT_BINARY_DIR}/academy-feasibility")
  set_tests_properties(host.academy.core_feasibility PROPERTIES TIMEOUT 75 LABELS "f10;h06-p06;process;feasibility")
endif()

# IA-01: one common provider service within the existing HOST; no Core API dependency.
set(host_ai_sources src/ai/service.cpp src/ai/credentials.cpp src/ai/https.cpp)
target_sources(TrekHost PRIVATE ${host_ai_sources})
if(WIN32)
  set(host_ai_platform_libraries winhttp advapi32)
else()
  find_package(PkgConfig REQUIRED)
  pkg_check_modules(HOST_CURL REQUIRED IMPORTED_TARGET libcurl>=7.85)
  set(host_ai_platform_libraries PkgConfig::HOST_CURL)
endif()
target_link_libraries(TrekHost PRIVATE ${host_ai_platform_libraries})
if(TREK_HOST_TESTS)
  add_executable(host_ai_tests tests/ai_tests.cpp ${host_ai_sources})
  target_compile_features(host_ai_tests PRIVATE cxx_std_20)
  target_compile_definitions(host_ai_tests PRIVATE TREK_HOST_STATIC_TEST)
  target_include_directories(host_ai_tests PRIVATE include)
  target_link_libraries(host_ai_tests PRIVATE jsoncons Threads::Threads ${host_ai_platform_libraries})
  add_test(NAME host.ai.offline COMMAND host_ai_tests "${CMAKE_CURRENT_BINARY_DIR}/ai-config-test.json")
  set_tests_properties(host.ai.offline PROPERTIES TIMEOUT 30 LABELS "h06;ia01;native")
  # Explicit opt-in only, never registered in CTest/CI.
  add_executable(host_ai_smoke EXCLUDE_FROM_ALL tests/ai_smoke.cpp)
  target_link_libraries(host_ai_smoke PRIVATE TrekHost)
endif()

if(TREK_HOST_TESTS)
  target_sources(host_biography_tests PRIVATE ${host_ai_sources})
  target_include_directories(host_biography_tests PRIVATE include)
  target_compile_definitions(host_biography_tests PRIVATE TREK_HOST_STATIC_TEST)
  target_link_libraries(host_biography_tests PRIVATE Threads::Threads ${host_ai_platform_libraries})
  # Product F10 sources, without TREK_F10_BIOGRAPHY_TESTING or receipt test access.
  add_executable(host_biography_ai_tests tests/biography_ai_tests.cpp ${f10_sources} ${host_ai_sources})
  add_dependencies(host_biography_ai_tests host_f10_rules)
  target_compile_features(host_biography_ai_tests PRIVATE cxx_std_20)
  target_compile_definitions(host_biography_ai_tests PRIVATE TREK_HOST_STATIC_TEST)
  target_include_directories(host_biography_ai_tests PRIVATE src include "${f10_rules_dir}")
  target_link_libraries(host_biography_ai_tests PRIVATE CoreRPG::CoreRPG jsoncons Threads::Threads ${host_ai_platform_libraries})
  add_test(NAME host.biography.openai COMMAND host_biography_ai_tests)
  set_tests_properties(host.biography.openai PROPERTIES TIMEOUT 30 LABELS "f10;ia02;native")
endif()

if(MSVC)
  target_compile_options(TrekHost PRIVATE /utf-8)
  if(TREK_HOST_TESTS)
    target_compile_options(host_biography_tests PRIVATE /utf-8)
    target_compile_options(host_biography_ai_tests PRIVATE /utf-8)
  endif()
endif()

if(TREK_HOST_TESTS)
  # Production constructors and genuine HOST profile; only HTTPS is simulated.
  add_executable(host_initial_biography_tests tests/initial_biography_tests.cpp
    ${host_sources} ${host_adapter_sources} ${f10_sources} ${host_ai_sources})
  add_dependencies(host_initial_biography_tests host_f10_rules)
  target_compile_features(host_initial_biography_tests PRIVATE cxx_std_20)
  target_compile_definitions(host_initial_biography_tests PRIVATE TREK_HOST_STATIC_TEST TREK_HOST_CORE_SHA="${host_core_sha}")
  target_include_directories(host_initial_biography_tests PRIVATE src include "${f10_rules_dir}")
  target_link_libraries(host_initial_biography_tests PRIVATE TrekF04Bridge host_academy_core jsoncons Threads::Threads ${host_ai_platform_libraries})
  set_target_properties(host_initial_biography_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  if(MSVC)
    target_compile_options(host_initial_biography_tests PRIVATE /utf-8)
  endif()
  add_test(NAME host.biography.initial_player COMMAND host_initial_biography_tests)
  set_tests_properties(host.biography.initial_player PROPERTIES TIMEOUT 45 LABELS "f10;ia03a;h03;native")
endif()

if(TREK_HOST_TESTS)
  # Acceptance runs through the product DLL. A separate composition of the same
  # native sources injects source and staging failures without product hooks.
  add_executable(host_academy_candidate_tests tests/academy_candidate_tests.cpp)
  target_include_directories(host_academy_candidate_tests PRIVATE src)
  target_link_libraries(host_academy_candidate_tests PRIVATE TrekHost TrekF04Bridge Threads::Threads)

  add_executable(host_academy_player_tests tests/academy_player_tests.cpp)
  target_include_directories(host_academy_player_tests PRIVATE src)
  target_link_libraries(host_academy_player_tests PRIVATE TrekHost TrekF04Bridge Threads::Threads)

  add_executable(host_academy_persistence_tests tests/academy_persistence_tests.cpp)
  target_include_directories(host_academy_persistence_tests PRIVATE src)
  target_link_libraries(host_academy_persistence_tests PRIVATE TrekHost TrekF04Bridge Threads::Threads)
  add_test(NAME host.academy.abi_process
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/academy_abi_process.py"
      "$<TARGET_FILE:host_academy_abi_tests>" "$<TARGET_FILE:host_academy_persistence_tests>"
      "${CMAKE_CURRENT_BINARY_DIR}/academy-abi")
  set_tests_properties(host.academy.abi_process PROPERTIES TIMEOUT 180 LABELS "h06;ia03c02;process;c-abi")
  add_test(NAME host.academy.abi_pagination
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/academy_abi_process.py" pagination
      "$<TARGET_FILE:host_academy_abi_tests>" "$<TARGET_FILE:host_academy_persistence_tests>"
      "${CMAKE_CURRENT_BINARY_DIR}/academy-abi")
  set_tests_properties(host.academy.abi_pagination PROPERTIES TIMEOUT 300 LABELS "h06;ia03c02;process;c-abi")

  add_library(host_academy_fault_runtime STATIC
    ${host_sources} src/f10/academy_campaign.cpp ${host_adapter_sources})
  add_dependencies(host_academy_fault_runtime host_f10_fixed_data)
  target_compile_features(host_academy_fault_runtime PUBLIC cxx_std_20)
  target_compile_definitions(host_academy_fault_runtime PUBLIC TREK_HOST_STATIC_TEST TREK_HOST_ACADEMY_TESTING
    PRIVATE TREK_HOST_CORE_SHA="${host_core_sha}")
  target_include_directories(host_academy_fault_runtime PUBLIC src include PRIVATE "${f10_rules_dir}")
  target_link_libraries(host_academy_fault_runtime PUBLIC TrekF04Bridge CoreRPG::CoreRPG PRIVATE jsoncons Threads::Threads)

  add_executable(host_academy_candidate_faults tests/academy_candidate_tests.cpp)
  target_link_libraries(host_academy_candidate_faults PRIVATE host_academy_fault_runtime)
  add_executable(host_academy_player_faults tests/academy_player_tests.cpp)
  target_link_libraries(host_academy_player_faults PRIVATE host_academy_fault_runtime)
  add_executable(host_academy_persistence_faults tests/academy_persistence_tests.cpp)
  target_link_libraries(host_academy_persistence_faults PRIVATE host_academy_fault_runtime)
  add_executable(host_academy_abi_faults tests/academy_abi_faults.cpp)
  target_link_libraries(host_academy_abi_faults PRIVATE host_academy_fault_runtime)
  set_target_properties(host_academy_abi_faults PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  add_test(NAME host.academy.abi_faults COMMAND host_academy_abi_faults)
  set_tests_properties(host.academy.abi_faults PROPERTIES TIMEOUT 45 LABELS "h06;ia03c02;fault-injection")

  set_target_properties(host_academy_candidate_tests host_academy_candidate_faults
    host_academy_player_tests host_academy_player_faults
    host_academy_persistence_tests host_academy_persistence_faults PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  if(MSVC)
    target_compile_options(host_academy_candidate_tests PRIVATE /utf-8)
    target_compile_options(host_academy_candidate_faults PRIVATE /utf-8)
    target_compile_options(host_academy_fault_runtime PRIVATE /utf-8)
    target_compile_options(host_academy_persistence_tests PRIVATE /utf-8)
    target_compile_options(host_academy_persistence_faults PRIVATE /utf-8)
  endif()
  foreach(case IN ITEMS b02_01 b02_02 b02_03 b02_04 b02_05 b02_06 b02_08 b02_09 b02_10 b02_11 b02_13 b02_15)
    add_test(NAME host.academy.${case} COMMAND host_academy_candidate_tests ${case})
    set_tests_properties(host.academy.${case} PROPERTIES TIMEOUT 30 LABELS "f10;ia03b02;native")
  endforeach()
  foreach(case IN ITEMS b02_07 b02_11_legacy b02_12)
    add_test(NAME host.academy.${case} COMMAND host_academy_candidate_faults ${case})
    set_tests_properties(host.academy.${case} PROPERTIES TIMEOUT 30 LABELS "f10;ia03b02;fault-injection")
  endforeach()
  foreach(case IN ITEMS b03t_01 b03t_02 b03t_03a b03t_03b b03t_03d b03t_03e)
    add_test(NAME host.academy.${case} COMMAND host_academy_player_tests ${case})
    set_tests_properties(host.academy.${case} PROPERTIES TIMEOUT 30 LABELS "h03;ia03b03-02;native")
  endforeach()
  foreach(case IN ITEMS b03t_03c b03t_bind_retry)
    add_test(NAME host.academy.${case} COMMAND host_academy_player_faults ${case})
    set_tests_properties(host.academy.${case} PROPERTIES TIMEOUT 30 LABELS "h03;ia03b03-02;fault-injection")
  endforeach()
  foreach(case IN ITEMS process negative advanced interruptions)
    add_test(NAME host.academy.persistence_${case}
      COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/tests/academy_persistence_process.py"
        ${case} "${CMAKE_CURRENT_BINARY_DIR}/a04" "$<TARGET_FILE:host_academy_persistence_tests>"
        "$<TARGET_FILE:host_academy_persistence_faults>")
    set_tests_properties(host.academy.persistence_${case} PROPERTIES TIMEOUT 150 LABELS "h04;ia03b03-03;process")
  endforeach()
endif()

if(TREK_HOST_TESTS)
  add_executable(host_navigation_tests tests/navigation_tests.cpp ${host_sources} ${host_adapter_sources})
  target_compile_features(host_navigation_tests PRIVATE cxx_std_20)
  target_compile_definitions(host_navigation_tests PRIVATE TREK_HOST_STATIC_TEST
    TREK_HOST_GATEWAY_TESTING F04_HOST_NAVIGATION_TESTING TREK_HOST_CORE_SHA="${host_core_sha}")
  target_include_directories(host_navigation_tests PRIVATE src tests include)
  target_link_libraries(host_navigation_tests PRIVATE TrekF04Bridge host_academy_core CoreRPG::CoreRPG Threads::Threads)
  set_target_properties(host_navigation_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
  foreach(case IN ITEMS 01 02 03 04 05 06 07 08 09 10 11 12 13 14)
    add_test(NAME host.navigation.CN2-${case} COMMAND host_navigation_tests ${case}
      "${CMAKE_CURRENT_BINARY_DIR}/nav/${case}")
    set_tests_properties(host.navigation.CN2-${case} PROPERTIES TIMEOUT 60 LABELS "h09-p03-c02;native")
  endforeach()
endif()

# B11 uses the product composition in a private executable. The QA catalog and
# test bootstrap never enter the shared bridge, HOST library or packaged build.
option(TREK_HOST_F06_B11_TESTS "Build the private F06-B11 native trial" OFF)
if(TREK_HOST_F06_B11_TESTS)
  if(NOT TREK_HOST_TESTS)
    message(FATAL_ERROR "The non-canonical B11 trial requires TREK_HOST_TESTS")
  endif()
  set(b11_dir "${CMAKE_CURRENT_BINARY_DIR}/generated/f06")
  set(b11_sources "${CMAKE_CURRENT_SOURCE_DIR}/src/f06")
  set(b11_generator "${star_trek_root}/desarrollo/tools/generation")
  set(b11_inputs "${star_trek_root}/sistemas/universe/generation")
  file(GLOB b11_ship_inputs CONFIGURE_DEPENDS
    "${star_trek_root}/mundo/lore/starships/classes/*.json"
    "${star_trek_root}/mundo/lore/starships/classes/shipboard_life/*.json")
  add_custom_command(OUTPUT "${b11_dir}/f06_world_data.h"
    COMMAND "${CMAKE_COMMAND}" -E env PYTHONDONTWRITEBYTECODE=1 "${Python3_EXECUTABLE}"
      "${b11_sources}/embed_world.py" "${b11_dir}/f06_world_data.h"
    DEPENDS "${b11_sources}/embed_world.py"
      "${b11_generator}/f06_b_world_reference.py" "${b11_generator}/astro_physics_v1.py"
      "${b11_generator}/generate_starship_instance.py" "${b11_generator}/generate_civilian_starship.py"
      "${b11_inputs}/f06_b_reference_catalog_v1.json"
      "${b11_inputs}/procedural_civilian_ship_design_profiles_v0.1.json"
      "${b11_inputs}/ship_staffing_generation_guidance_v0.1.json"
      "${star_trek_root}/desarrollo/validation/fixtures/f06_b/world_request_v1.json"
      ${b11_ship_inputs}
    VERBATIM)
  add_custom_command(OUTPUT "${b11_dir}/f04_b11_bridge.inc"
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/src/navigation/compose_f04_bridge.py"
      "${GIT_EXECUTABLE}" "${nav_bridge_copy}"
      "${b11_sources}/f04_host_world.patch" "${b11_dir}/f04_b11_bridge.inc"
    DEPENDS "${nav_bridge_copy}" "${b11_sources}/f04_host_world.patch"
      src/navigation/compose_f04_bridge.py
    VERBATIM)
  add_custom_target(host_f06_b11_data DEPENDS
    "${b11_dir}/f06_world_data.h" "${b11_dir}/f04_b11_bridge.inc")
  add_executable(host_f06_b11_tests "${f04_source_dir}/f04_host_bridge.cpp")
  add_dependencies(host_f06_b11_data host_nav_bridge)
  add_dependencies(host_f06_b11_tests host_f06_b11_data host_nav_chart)
  target_compile_features(host_f06_b11_tests PRIVATE cxx_std_20)
  target_compile_definitions(host_f06_b11_tests PRIVATE F04_HOST_B11_TESTING
    $<TARGET_PROPERTY:TrekF04Bridge,COMPILE_DEFINITIONS>)
  target_include_directories(host_f06_b11_tests PRIVATE "${b11_dir}" "${b11_sources}" tests
    $<TARGET_PROPERTY:TrekF04Bridge,INCLUDE_DIRECTORIES>)
  target_link_libraries(host_f06_b11_tests PRIVATE CoreRPG::CoreRPG TrekF05Language)
  if(WIN32)
    target_link_libraries(host_f06_b11_tests PRIVATE psapi)
  endif()
  if(MSVC)
    target_compile_options(host_f06_b11_tests PRIVATE /permissive- /EHsc /utf-8)
  endif()
  foreach(case IN ITEMS materialization replay persistence history privacy units process_save process_load)
    add_test(NAME host.f06_b11.${case} COMMAND host_f06_b11_tests ${case}
      "${b11_dir}/${case}" "${f04_source_dir}/../tests/fixtures")
    set_tests_properties(host.f06_b11.${case} PROPERTIES TIMEOUT 90 LABELS "f06-b11;native")
  endforeach()
  set_tests_properties(host.f06_b11.process_save PROPERTIES FIXTURES_SETUP f06_b11_archive)
  set_tests_properties(host.f06_b11.process_load PROPERTIES FIXTURES_REQUIRED f06_b11_archive)
endif()
