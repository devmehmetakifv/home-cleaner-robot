cmake_minimum_required(VERSION 3.8)
project(homecleanerbot_navigation)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Install directories
install(DIRECTORY
  config
  launch
  behavior_trees
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
