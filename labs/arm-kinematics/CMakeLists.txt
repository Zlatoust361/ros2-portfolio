cmake_minimum_required(VERSION 3.8)
project(planar_arm_ik)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
rosidl_generate_interfaces(${PROJECT_NAME} "srv/SolveIK.srv")
ament_export_dependencies(rosidl_default_runtime)

install(PROGRAMS solution/ik_server.py DESTINATION lib/${PROJECT_NAME} RENAME ik_server)
install(FILES solution/kinematics.py DESTINATION lib/${PROJECT_NAME})
ament_package()
