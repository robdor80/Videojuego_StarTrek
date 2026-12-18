cmake_minimum_required(VERSION 3.25)
project(TrekF11A2 LANGUAGES CXX)
enable_testing()
add_subdirectory(.. "${CMAKE_CURRENT_BINARY_DIR}/legacy")
include(../../f04/a2/attach.cmake)
f04_attach_a2(TrekF04Bridge "${CMAKE_CURRENT_SOURCE_DIR}/../../f04/src/f04_bridge.cpp"
              "${CMAKE_CURRENT_BINARY_DIR}/generated/f04_bridge_a2.cpp")
include(../../f04/a2/tests/attach_tests.cmake)
f04_a2_composition_test(f11_a2_native TrekF04Bridge "${CMAKE_CURRENT_BINARY_DIR}/legacy/f05/f04" F11)
