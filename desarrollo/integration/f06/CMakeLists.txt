cmake_minimum_required(VERSION 3.25)
project(TrekF06 LANGUAGES CXX)
# The existing F04 bridge owns the ONLY session, Core WorldState, clock,
# version pin, save/load and F05 order pipeline. No separate sensor world.
add_subdirectory(../f05 "${CMAKE_CURRENT_BINARY_DIR}/f05")
# F04 and its CMakeLists are frozen by a historical SHA-256 oracle.
# Build F06 through an audited-source overlay in the ignored build tree, never
# by modifying the original F04 files or regenerating historical oracles.
find_package(Python3 REQUIRED COMPONENTS Interpreter)
set(F06_BRIDGE_SOURCE "${CMAKE_CURRENT_BINARY_DIR}/generated/f04_bridge_f06.cpp")
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/assemble_f04_bridge.py"
  --source "${CMAKE_CURRENT_SOURCE_DIR}/../f04/src/f04_bridge.cpp"
  --out "${F06_BRIDGE_SOURCE}"
 COMMAND_ERROR_IS_FATAL ANY
)
include(../f04/a2/attach.cmake)
f04_attach_a2(TrekF04Bridge "${F06_BRIDGE_SOURCE}"
              "${CMAKE_CURRENT_BINARY_DIR}/generated/f04_bridge_f06_a2.cpp")
target_compile_definitions(TrekF04Bridge PRIVATE F06_ENABLE_SENSORS=1)
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/generate_sensor_profiles.py"
  --out "${CMAKE_CURRENT_BINARY_DIR}/generated/f06_profiles_generated.h"
 COMMAND_ERROR_IS_FATAL ANY
)
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/generate_equipment_catalog.py"
  --out "${CMAKE_CURRENT_BINARY_DIR}/generated/f06_equipment_catalog_generated.h"
 COMMAND_ERROR_IS_FATAL ANY
)
set(F06_QA_PHYSICAL "${CMAKE_CURRENT_BINARY_DIR}/generated/aster_f06_physical.json")
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/../../tools/generation/enrich_aster_f06_v1.py"
  --source "${CMAKE_CURRENT_SOURCE_DIR}/fixtures/aster_f06_qa.json"
  --output "${F06_QA_PHYSICAL}"
 COMMAND_ERROR_IS_FATAL ANY
)
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/build_validation_system.py"
  --source "${F06_QA_PHYSICAL}"
  --out "${CMAKE_CURRENT_BINARY_DIR}/generated/f06_demo_system_generated.h"
 COMMAND_ERROR_IS_FATAL ANY
)
execute_process(
 COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/build_aster_science.py"
  --source "${F06_QA_PHYSICAL}"
  --out "${CMAKE_CURRENT_BINARY_DIR}/generated/f06_aster_science_generated.h"
 COMMAND_ERROR_IS_FATAL ANY
)
target_include_directories(TrekF04Bridge PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include"
 PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src" "${CMAKE_CURRENT_SOURCE_DIR}/../f04/src"
  "${CMAKE_CURRENT_BINARY_DIR}/generated")

enable_testing()
add_executable(f06_tests tests/f06_tests.cpp)
target_link_libraries(f06_tests PRIVATE TrekF04Bridge CoreRPG::CoreRPG)
target_compile_features(f06_tests PRIVATE cxx_std_20)
target_include_directories(f06_tests PRIVATE "${CMAKE_CURRENT_BINARY_DIR}/generated")
# Live Aster interactive QA. Uses the same native bridge, Core clock and
# test-only world frames; no Unreal/LCARS is needed to run the first watch.
add_executable(f06_aster_runner qa/aster_runner.cpp)
target_link_libraries(f06_aster_runner PRIVATE TrekF04Bridge CoreRPG::CoreRPG)
target_compile_features(f06_aster_runner PRIVATE cxx_std_20)
if(MSVC)
 target_compile_options(f06_aster_runner PRIVATE /utf-8)
endif()
target_include_directories(f06_aster_runner PRIVATE "${CMAKE_CURRENT_BINARY_DIR}/generated")
set_target_properties(f06_aster_runner PROPERTIES
 RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
add_test(NAME f06.aster_runner_protocol COMMAND
 "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_SOURCE_DIR}/qa/test_aster_runner.py"
 --runner "$<TARGET_FILE:f06_aster_runner>")

# Windows needs the F04 DLL beside the test executable.
set_target_properties(f06_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
foreach(scenario IN ITEMS quiet detection partial loss reacquire focused stale unauthorized save_load eight_hours degraded science_queue tracking tracking_capacity_recovery area_scan notices_cursor power_queue f05_order world_feed profiles configuration config_live search diagnostics results_compare categories mini_system bis_science bis_science_corrob bis_timed bis_timed_interrupt bis_environment bis_power bis_sections bis_sections_modes computer_empty computer_focus computer_interference computer_failure)
 add_test(NAME f06.${scenario} COMMAND f06_tests ${scenario})
endforeach()

add_executable(f06_equipment_tests tests/f06_equipment_tests.cpp)
target_link_libraries(f06_equipment_tests PRIVATE TrekF04Bridge CoreRPG::CoreRPG)
target_compile_features(f06_equipment_tests PRIVATE cxx_std_20)
set_target_properties(f06_equipment_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/f05/f04")
add_test(NAME f06.equipment_contract COMMAND f06_equipment_tests)
add_test(NAME f06.aster_x1_acceptance COMMAND "${Python3_EXECUTABLE}"
 "${CMAKE_CURRENT_SOURCE_DIR}/qa/test_aster_x1.py" --runner "$<TARGET_FILE:f06_aster_runner>"
 --output-dir "${CMAKE_CURRENT_BINARY_DIR}/x1")

add_test(NAME f06.aster_eight_hours_separate COMMAND "${Python3_EXECUTABLE}"
 "${CMAKE_CURRENT_SOURCE_DIR}/qa/test_aster_eight_hours.py" --runner "$<TARGET_FILE:f06_aster_runner>"
 --output-dir "${CMAKE_CURRENT_BINARY_DIR}/eight-hours")
add_test(NAME f06.aster_ux_contract COMMAND "${Python3_EXECUTABLE}"
 "${CMAKE_CURRENT_SOURCE_DIR}/qa/test_aster_ux.py" --runner "$<TARGET_FILE:f06_aster_runner>"
 --output-dir "${CMAKE_CURRENT_BINARY_DIR}/ux")
add_test(NAME f06.equipment_catalog_integrity COMMAND "${Python3_EXECUTABLE}"
 "${CMAKE_CURRENT_SOURCE_DIR}/qa/test_equipment_catalog.py"
 --output-dir "${CMAKE_CURRENT_BINARY_DIR}/catalog-negatives")

include(../f04/a2/tests/attach_tests.cmake)
f04_a2_composition_test(f06_a2_native TrekF04Bridge "${CMAKE_CURRENT_BINARY_DIR}/f05/f04" F06)
f04_a2_composition_test(f05_a2_in_f06 TrekF04Bridge "${CMAKE_CURRENT_BINARY_DIR}/f05/f04" F05)
