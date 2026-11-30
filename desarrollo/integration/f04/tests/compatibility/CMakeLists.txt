cmake_minimum_required(VERSION 3.25)
project(TrekF04HistoricalCompatibility LANGUAGES CXX)

# The official runner owns a fresh source snapshot and build tree for each run.
if(NOT MSVC OR NOT CMAKE_SIZEOF_VOID_P EQUAL 8)
  message(FATAL_ERROR "Historical compatibility requires native x64 MSVC")
endif()
string(LENGTH "${CANDIDATE_CORE_SHA}" sha_length)
if(NOT sha_length EQUAL 40 OR NOT CANDIDATE_CORE_SHA MATCHES "^[0-9a-f]+$")
  message(FATAL_ERROR "A full candidate Core SHA is required")
endif()
if(NOT IS_DIRECTORY "${CANDIDATE_CORE_SOURCE}" OR NOT IS_DIRECTORY "${HISTORICAL_F04_SOURCE}")
  message(FATAL_ERROR "Isolated certification source snapshots are required")
endif()

find_package(Python3 REQUIRED COMPONENTS Interpreter)
execute_process(COMMAND "${Python3_EXECUTABLE}" "${HISTORICAL_F04_SOURCE}/generate_catalog.py"
  "${CMAKE_CURRENT_BINARY_DIR}/f04_catalog.h" COMMAND_ERROR_IS_FATAL ANY)
set(BUILD_TESTING OFF CACHE BOOL "" FORCE)
set(CORERPG_BUILD_CONTENT_JSON OFF CACHE BOOL "" FORCE)
# Keep compiler runtime code in the recorded project artifacts.
set(CMAKE_MSVC_RUNTIME_LIBRARY MultiThreaded)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/native")
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/native")
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/native")
add_subdirectory("${CANDIDATE_CORE_SOURCE}" core EXCLUDE_FROM_ALL)

add_library(TrekF04HistoricalCompatibility SHARED "${HISTORICAL_F04_SOURCE}/src/f04_bridge.cpp")
target_link_libraries(TrekF04HistoricalCompatibility PRIVATE CoreRPG::CoreRPG)
target_include_directories(TrekF04HistoricalCompatibility PUBLIC "${HISTORICAL_F04_SOURCE}/include"
  PRIVATE "${CMAKE_CURRENT_BINARY_DIR}")
target_compile_features(TrekF04HistoricalCompatibility PRIVATE cxx_std_20)
target_compile_definitions(TrekF04HistoricalCompatibility PRIVATE F04_BRIDGE_BUILD F04_HISTORY_CORE=1
  F04_HISTORY_TESTING=1 F04_CORE_SHA="${CANDIDATE_CORE_SHA}")
target_compile_options(TrekF04HistoricalCompatibility PRIVATE /W4 /permissive- /EHsc /utf-8)

foreach(tool IN ITEMS campaign audit)
  add_executable(f04_history_${tool} "${HISTORICAL_F04_SOURCE}/tests/history_${tool}.cpp")
  target_link_libraries(f04_history_${tool} PRIVATE TrekF04HistoricalCompatibility CoreRPG::CoreRPG)
  target_compile_features(f04_history_${tool} PRIVATE cxx_std_20)
endforeach()
target_link_libraries(f04_history_campaign PRIVATE psapi)
