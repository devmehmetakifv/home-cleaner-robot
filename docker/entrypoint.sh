#!/bin/bash
set -e

# Source ROS 2 environment
source /opt/ros/${ROS_DISTRO}/setup.bash

# Source workspace if it exists
if [ -f /home/ros2_ws/install/setup.bash ]; then
    source /home/ros2_ws/install/setup.bash
fi

# Execute the command passed to the container
exec "$@"
