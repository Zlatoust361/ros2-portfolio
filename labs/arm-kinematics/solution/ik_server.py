#!/usr/bin/env python3
"""ROS 2 service for the reference 1.0 m + 0.8 m planar arm."""
import math

import rclpy
from rclpy.node import Node

from kinematics import inverse_kinematics
from planar_arm_ik.srv import SolveIK


def solve(request, response):
    if not (math.isfinite(request.x) and math.isfinite(request.y)):
        response.message = "Coordinates must be finite"
        return response

    angles = inverse_kinematics(request.x, request.y, 1.0, 0.8, request.elbow_up)
    if angles is None:
        response.message = "Outside workspace"
        return response

    response.success = True
    response.angles = [float(angle) for angle in angles]
    return response


def main():
    rclpy.init()
    node = Node("planar_ik_server")
    try:
        node.create_service(SolveIK, "solve_ik", solve)
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
