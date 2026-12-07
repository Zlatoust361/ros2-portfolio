"""Integration check. Run with the installed ik_server already running."""
import math

import rclpy
from planar_arm_ik.srv import SolveIK


def main():
    rclpy.init()
    node = rclpy.create_node("planar_ik_check")
    try:
        client = node.create_client(SolveIK, "solve_ik")
        if not client.wait_for_service(timeout_sec=20):
            raise RuntimeError("solve_ik unavailable after 20 s")

        for x, y, up, reachable in [
            (1.0, 0.8, True, True), (1.0, 0.8, False, True),
            (1.8, 0.0, True, True), (0.2, 0.0, True, True),
            (1.81, 0.0, True, False), (0.19, 0.0, True, False),
            (float("nan"), 0.0, True, False), (-1.0, 0.8, True, True),
        ]:
            future = client.call_async(SolveIK.Request(x=x, y=y, elbow_up=up))
            rclpy.spin_until_future_complete(node, future, timeout_sec=5)
            if not future.done():
                raise RuntimeError(f"No response for {(x, y)}")
            answer = future.result()
            assert answer.success == reachable
            if reachable:
                q1, q2 = answer.angles
                ex = math.cos(q1) + 0.8 * math.cos(q1 + q2) - x
                ey = math.sin(q1) + 0.8 * math.sin(q1 + q2) - y
                assert math.hypot(ex, ey) <= 1e-6
                if y:
                    assert (q2 > 0) == up
            else:
                assert len(answer.angles) == 0 and answer.message
            print(f"({x}, {y}), elbow_up={up}: {list(answer.angles)} {answer.message}")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
