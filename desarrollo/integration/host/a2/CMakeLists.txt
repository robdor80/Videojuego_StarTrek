cmake_minimum_required(VERSION 3.25)
project(TrekHostA2 LANGUAGES C CXX)
enable_testing()
# All native HOST entry points in this product variant use the A2 bridge.
add_compile_definitions(TREK_HOST_A2=1)
add_subdirectory(.. "${CMAKE_CURRENT_BINARY_DIR}/legacy")
include(../../f04/a2/attach.cmake)
f04_attach_a2(TrekF04Bridge
              "${CMAKE_CURRENT_BINARY_DIR}/legacy/generated/navigation/f04_navigation_bridge.inc"
              "${CMAKE_CURRENT_BINARY_DIR}/generated/f04_navigation_bridge_a2.inc")
add_dependencies(TrekF04Bridge_a2 host_nav_bridge)
if(TREK_HOST_TESTS)
  if(TREK_HOST_F11_READS)
    target_compile_definitions(host_navigation_tests PRIVATE TREK_HOST_A2_TEST_F11_READS=1)
  endif()
  add_test(NAME host.valhalla_a2.T14-A COMMAND host_navigation_tests a2
    "${CMAKE_CURRENT_BINARY_DIR}/nav/a2")
  set_tests_properties(host.valhalla_a2.T14-A PROPERTIES TIMEOUT 60 LABELS "native;val-cor-03b")
endif()
