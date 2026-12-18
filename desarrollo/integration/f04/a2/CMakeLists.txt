cmake_minimum_required(VERSION 3.25)
project(TrekF04A2 LANGUAGES CXX)
enable_testing()
add_subdirectory(.. "${CMAKE_CURRENT_BINARY_DIR}/legacy")
include(attach.cmake)
f04_attach_a2(TrekF04Bridge "${CMAKE_CURRENT_SOURCE_DIR}/../src/f04_bridge.cpp"
              "${CMAKE_CURRENT_BINARY_DIR}/generated/f04_bridge_a2.cpp")

option(F04_A2_ENABLE_FIXTURES "Build isolated A2 military logic fixtures" OFF)
if(F04_A2_ENABLE_FIXTURES)
  target_compile_definitions(TrekF04Bridge PUBLIC F04_A2_ENABLE_FIXTURES)
endif()

add_executable(f04_a2_tests tests/f04_a2_tests.cpp)
target_link_libraries(f04_a2_tests PRIVATE TrekF04Bridge CoreRPG::CoreRPG)
target_compile_features(f04_a2_tests PRIVATE cxx_std_20)
set_target_properties(f04_a2_tests PROPERTIES RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/legacy")
foreach(case IN ITEMS T02 T03 T04 T05 T06 T07 T08 T10 T14-F)
  add_test(NAME f04.a2.${case} COMMAND f04_a2_tests ${case})
endforeach()
add_test(NAME f04.a2.T09-save COMMAND f04_a2_tests T09-save "${CMAKE_CURRENT_BINARY_DIR}/a2.f04")
set_tests_properties(f04.a2.T09-save PROPERTIES FIXTURES_SETUP a2_save)
add_test(NAME f04.a2.T09-load COMMAND f04_a2_tests T09-load "${CMAKE_CURRENT_BINARY_DIR}/a2.f04")
set_tests_properties(f04.a2.T09-load PROPERTIES FIXTURES_REQUIRED a2_save)
if(F04_ENABLE_HISTORY)
  add_test(NAME f04.a2.T13 COMMAND "${CMAKE_COMMAND}"
    -DPROGRAM=$<TARGET_FILE:f04_a2_tests> -DROOT=${CMAKE_CURRENT_BINARY_DIR}
    -P "${CMAKE_CURRENT_SOURCE_DIR}/tests/history_test.cmake")
endif()
find_package(Python3 REQUIRED COMPONENTS Interpreter)
add_test(NAME f04.a2.T01 COMMAND "${Python3_EXECUTABLE}"
         "${CMAKE_CURRENT_SOURCE_DIR}/tests/test_ag02.py" "${CMAKE_CURRENT_BINARY_DIR}")
add_test(NAME f04.a2.T15 COMMAND "${Python3_EXECUTABLE}"
         "${CMAKE_CURRENT_SOURCE_DIR}/tests/test_integrity.py")
