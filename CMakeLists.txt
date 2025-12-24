cmake_minimum_required(VERSION 3.14)
project(tw_gradcs_algorithms VERSION 1.0.0 LANGUAGES C CXX)

# 設定 C++ 標準（Set C++ Standard）
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# 設定 C 標準（Set C Standard）
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

# 編譯選項（Compiler Options）
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# 啟用測試（Enable Testing）
enable_testing()

# 尋找 Google Test（Find Google Test）
find_package(GTest QUIET)
if(NOT GTest_FOUND)
    # 如果系統沒有安裝 GTest，使用 FetchContent 下載
    include(FetchContent)
    FetchContent_Declare(
        googletest
        GIT_REPOSITORY https://github.com/google/googletest.git
        GIT_TAG v1.14.0
    )
    FetchContent_MakeAvailable(googletest)
endif()

# 收集所有 C++ 原始檔（Collect all C++ source files）
file(GLOB_RECURSE CPP_SOURCES
    "${CMAKE_SOURCE_DIR}/*/cpp/*.cpp"
)

# 收集所有 C 原始檔（Collect all C source files）
file(GLOB_RECURSE C_SOURCES
    "${CMAKE_SOURCE_DIR}/*/c/*.c"
)

# 收集所有測試檔案（Collect all test files）
file(GLOB_RECURSE TEST_SOURCES
    "${CMAKE_SOURCE_DIR}/tests/cpp/*.cpp"
    "${CMAKE_SOURCE_DIR}/tests/c/*.c"
)

# 建立主要函式庫（Create main library）
if(CPP_SOURCES)
    add_library(algorithms_cpp ${CPP_SOURCES})
    target_include_directories(algorithms_cpp PUBLIC
        ${CMAKE_SOURCE_DIR}
    )
endif()

if(C_SOURCES)
    add_library(algorithms_c ${C_SOURCES})
    target_include_directories(algorithms_c PUBLIC
        ${CMAKE_SOURCE_DIR}
    )
endif()

# 建立測試執行檔（Create test executable）
if(TEST_SOURCES)
    add_executable(run_tests ${TEST_SOURCES})
    target_link_libraries(run_tests
        GTest::gtest_main
    )
    if(TARGET algorithms_cpp)
        target_link_libraries(run_tests algorithms_cpp)
    endif()
    if(TARGET algorithms_c)
        target_link_libraries(run_tests algorithms_c)
    endif()

    include(GoogleTest)
    gtest_discover_tests(run_tests)
endif()

# 顯示建置資訊（Display build information）
message(STATUS "")
message(STATUS "=== tw-gradcs-algorithms ===")
message(STATUS "C++ Standard: ${CMAKE_CXX_STANDARD}")
message(STATUS "C Standard: ${CMAKE_C_STANDARD}")
message(STATUS "Build Type: ${CMAKE_BUILD_TYPE}")
message(STATUS "")
