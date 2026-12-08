"""Numerical acceptance tests for the reference solution."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent / "solution"))
from kinematics import forward_kinematics, inverse_kinematics


@pytest.mark.parametrize("elbow_up", [True, False])
@pytest.mark.parametrize("x,y", [(1.0, 0.8), (-1.0, 0.8), (1.8, 0.0), (0.2, 0.0)])
def test_cartesian_residual(x, y, elbow_up):
    q1, q2 = inverse_kinematics(x, y, 1, 0.8, elbow_up)
    pose = forward_kinematics([(q1, 0, 1, 0), (q2, 0, 0.8, 0)])
    assert math.hypot(pose[0, 3] - x, pose[1, 3] - y) <= 1e-6
    if y:
        assert (q2 > 0) == elbow_up


@pytest.mark.parametrize("x,y", [(1.81, 0), (0.19, 0), (1e300, 1e300)])
def test_unreachable(x, y):
    assert inverse_kinematics(x, y, 1, 0.8) is None


def test_roundoff_at_outer_boundary():
    assert inverse_kinematics(0.1 + 0.2, 0, 0.1, 0.2) is not None
