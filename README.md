# HomeCleanerBot

Autonomous indoor cleaning robot simulation for CSE412 Robotics Course at Istanbul Health and Technology University.

## Features

- **SLAM Mapping**: Uses `slam_toolbox` for real-time map generation
- **Autonomous Navigation**: Full Nav2 stack with obstacle avoidance
- **Coverage Planning**: Boustrophedon (lawn-mower) pattern for complete floor coverage
- **Robot Behaviors**: State machine managing IDLE, MAPPING, CLEANING, and DOCKING states
- **Docker Support**: Complete containerized environment

## Quick Start

### Prerequisites

- Docker installed on your system
- X11 display server (for GUI applications)

### Build Docker Image

```bash
docker build -t homecleanerbot .
```

### Run the Simulation

#### Option 1: Mapping Mode (First Run)

Map the environment before cleaning:

```bash
# Allow X11 connections
xhost +local:docker

# Run mapping mode
docker run --rm -it \
  --env DISPLAY=$DISPLAY \
  --volume /tmp/.X11-unix:/tmp/.X11-unix \
  --device /dev/dri \
  homecleanerbot \
  ros2 launch homecleanerbot_bringup mapping.launch.py
```

Use the teleop keyboard (opens in separate terminal) to drive the robot around and explore the environment. The map will be built in real-time and displayed in RViz.

To save the map:
```bash
# In another terminal, inside the container
ros2 service call /slam_toolbox/save_map slam_toolbox/srv/SaveMap "{name: {data: '/home/ros2_ws/maps/home_map'}}"
```

#### Option 2: Cleaning Mode (With Saved Map)

After mapping, run the cleaning operation:

```bash
docker run --rm -it \
  --env DISPLAY=$DISPLAY \
  --volume /tmp/.X11-unix:/tmp/.X11-unix \
  --device /dev/dri \
  --volume ./maps:/home/ros2_ws/maps \
  homecleanerbot \
  ros2 launch homecleanerbot_bringup cleaning.launch.py
```

## RViz Commands

### Start Cleaning

```bash
ros2 topic pub --once /cleaning/start std_msgs/Empty
```

Or call the service:
```bash
ros2 service call /start_cleaning std_srvs/srv/Trigger
```

### Stop Cleaning

```bash
ros2 topic pub --once /cleaning/stop std_msgs/Empty
```

Or call the service:
```bash
ros2 service call /stop_cleaning std_srvs/srv/Trigger
```

### Check Robot State

```bash
ros2 topic echo /robot_state
```

## Project Structure

```
home-cleaner-robot/
├── Dockerfile                    # Docker configuration
├── docker/
│   └── entrypoint.sh            # Container entrypoint
├── src/
│   ├── homecleanerbot_description/   # Robot URDF and meshes
│   │   ├── urdf/
│   │   │   ├── robot.urdf.xacro
│   │   │   ├── robot_core.xacro
│   │   │   ├── lidar.xacro
│   │   │   └── gazebo_plugins.xacro
│   │   └── launch/
│   ├── homecleanerbot_gazebo/        # Gazebo world and simulation
│   │   ├── worlds/
│   │   │   └── home.sdf
│   │   └── launch/
│   ├── homecleanerbot_slam/          # SLAM configuration
│   │   ├── config/
│   │   │   ├── slam_params.yaml
│   │   │   └── localization_params.yaml
│   │   └── launch/
│   ├── homecleanerbot_navigation/    # Nav2 configuration
│   │   ├── config/
│   │   │   ├── nav2_params.yaml
│   │   │   └── coverage_params.yaml
│   │   └── launch/
│   ├── homecleanerbot_behaviors/     # Robot state machine
│   │   ├── scripts/
│   │   │   ├── behavior_manager.py
│   │   │   ├── coverage_planner.py
│   │   │   └── cleaning_controller.py
│   │   └── launch/
│   └── homecleanerbot_bringup/       # Top-level launch files
│       ├── launch/
│       │   ├── mapping.launch.py
│       │   ├── cleaning.launch.py
│       │   └── simulation.launch.py
│       └── rviz/
├── maps/                         # Saved maps directory
└── openspec/                     # Project specifications
```

## Robot Description

- **Type**: Differential drive robot
- **Dimensions**: ~0.35m diameter circular chassis
- **Sensors**: 360° 2D LiDAR (12m range)
- **Drive**: 2 powered wheels + 2 caster wheels

## Home Environment

- **Layout**: 2+1 apartment (~8m x 6m)
  - Living Room (top section)
  - Two Bedrooms (bottom left and right)
  - Central Hall
- **Charging Station**: Located in Living Room corner (x=1.0, y=5.0)

## Coverage Planner

The robot uses a boustrophedon (back-and-forth) coverage pattern:
- Swath width: 0.35m (robot diameter)
- Overlap: 0.05m for complete coverage
- Pattern: Systematic parallel lines through each room

### Justification

We selected the boustrophedon coverage pattern because:
1. It provides complete area coverage with minimal overlap
2. Commonly used in commercial robotic vacuum cleaners
3. Efficient for rectangular room layouts
4. Easy to implement and understand
5. Integrates well with Nav2's waypoint navigation

## Technical Stack

| Component | Technology |
|-----------|------------|
| OS | Ubuntu 22.04 |
| ROS | ROS 2 Humble |
| Simulator | Gazebo Harmonic |
| SLAM | slam_toolbox |
| Navigation | Nav2 |
| Robot Model | URDF/Xacro |
| World | SDF |

## Troubleshooting

### Display Issues

If you see display errors:
```bash
xhost +local:docker
```

### GPU Acceleration

For better Gazebo performance:
```bash
docker run --rm -it \
  --gpus all \
  --env DISPLAY=$DISPLAY \
  ...
```

### Map Not Saving

Ensure the maps directory exists and is mounted:
```bash
mkdir -p ./maps
docker run --rm -it \
  --volume ./maps:/home/ros2_ws/maps \
  ...
```

## Authors

- Student 1: [Name]
- Student 2: [Name]

## License

MIT License - For educational purposes.

## References

- [ROS 2 Humble Documentation](https://docs.ros.org/en/humble/)
- [Nav2 Documentation](https://navigation.ros.org/)
- [slam_toolbox](https://github.com/SteveMacenski/slam_toolbox)
- [Gazebo Sim](https://gazebosim.org/)
