#!/usr/bin/env bash
# Build in a temporary workspace; leave an existing colcon workspace untouched.
set -eo pipefail
source /opt/ros/jazzy/setup.bash
lab="$(cd "$(dirname "$0")" && pwd)"
workspace="$(mktemp -d)"
cd "$workspace"
cleanup() {
  if [[ -n "${server_pid:-}" ]]; then
    kill "$server_pid" 2>/dev/null || true
    wait "$server_pid" 2>/dev/null || true
  fi
  rm -rf -- "$workspace"
}
trap cleanup EXIT
colcon build --base-paths "$lab" --packages-select planar_arm_ik
source install/setup.bash
# Start the installed executable directly so the trap owns the server process.
export ROS_DOMAIN_ID="${ROS_DOMAIN_ID:-91}"
"$(ros2 pkg prefix planar_arm_ik)/lib/planar_arm_ik/ik_server" &
server_pid=$!
python3 "$lab/check_service.py"
