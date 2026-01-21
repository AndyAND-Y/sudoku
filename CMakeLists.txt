cmake_minimum_required(VERSION 3.15) 
project(${SKBUILD_PROJECT_NAME} LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(pybind11 CONFIG REQUIRED)

# Build the module
pybind11_add_module(sudoku_cpp solvers/bitmask.cpp)
set_target_properties(sudoku_cpp PROPERTIES LIBRARY_OUTPUT_DIRECTORY "${CMAKE_SOURCE_DIR}/solvers")

install(TARGETS sudoku_cpp DESTINATION solvers)