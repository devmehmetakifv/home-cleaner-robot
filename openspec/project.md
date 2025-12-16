# Project Context

## Purpose
HomeCleanerBot is an autonomous indoor cleaning robot simulation for the CSE412 Robotics course at Istanbul Health and Technology University. The project demonstrates:
- SLAM-based mapping of a home environment
- Autonomous navigation using Nav2
- Full coverage path planning for cleaning tasks
- Docking behavior (return to charging station)

The simulation runs in Gazebo with ROS 2 and is fully containerized with Docker.

## Tech Stack
- **OS**: Ubuntu 22.04 (inside Docker)
- **ROS Version**: ROS 2 Humble Hawksbill
- **Simulator**: Gazebo Garden or Gazebo Harmonic
- **SLAM**: slam_toolbox
- **Navigation**: Nav2 (Navigation2 Stack)
- **Coverage Planner**: opennav_coverage (or fields2cover-based planner)
- **Robot Description**: URDF/Xacro
- **World Description**: SDF (Simulation Description Format)
- **Containerization**: Docker
- **Languages**: Python 3, XML, YAML
- **Visualization**: RViz2

## Project Conventions

### Code Style
- **Python**: Follow PEP 8 style guide
- **XML/URDF**: 2-space indentation, descriptive element names
- **YAML**: 2-space indentation for ROS 2 params
- **Naming**:
  - ROS nodes: `snake_case` (e.g., `cleaning_behavior_node`)
  - Topics: `snake_case` with namespaces (e.g., `/homecleanerbot/cmd_vel`)
  - Packages: `snake_case` (e.g., `homecleanerbot_description`)
  - Launch files: `<purpose>.launch.py` (e.g., `slam.launch.py`)

### Architecture Patterns
- **Package Structure**: Modular ROS 2 packages
  - `homecleanerbot_description` - Robot URDF, meshes
  - `homecleanerbot_gazebo` - World files, Gazebo launch
  - `homecleanerbot_slam` - SLAM configuration and launch
  - `homecleanerbot_navigation` - Nav2 configuration and launch
  - `homecleanerbot_behaviors` - Custom behavior nodes (cleaning, docking)
  - `homecleanerbot_bringup` - Top-level launch files
- **Behavior Pattern**: State machine or behavior tree for robot modes
- **Configuration**: YAML parameter files for all configurable values

### Testing Strategy
- **Simulation Testing**: All behaviors tested in Gazebo before demo
- **Map Quality**: Verify SLAM produces accurate, complete maps
- **Coverage Verification**: Ensure coverage planner visits all accessible areas
- **Docking Success**: Robot must reliably return to charging station
- **Docker Testing**: Full build and run cycle must work from scratch

### Git Workflow
- **Main Branch**: `main` - stable, working code
- **Feature Branches**: `feature/<description>` for new features
- **Commit Messages**: Descriptive, present tense (e.g., "Add SLAM launch file")
- **No large binaries**: Use `.gitignore` for build artifacts, maps stored separately

## Domain Context

### Robot Operation Modes
1. **Mapping Mode**: First run - robot explores environment, builds and saves map
2. **Cleaning Mode**: Coverage planner guides robot through entire home
3. **Docking Mode**: Robot returns to charging station when done or commanded

### Key ROS 2 Concepts
- **TF Tree**: Robot frames (base_link → sensors) must be properly configured
- **Costmaps**: Nav2 uses global/local costmaps for navigation
- **Action Servers**: Nav2 uses actions for navigation goals
- **Lifecycle Nodes**: Nav2 nodes follow lifecycle management

### Home Layout Requirements
- 2+1 layout: 2 bedrooms + 1 living area (or similar)
- Walls are mandatory
- Furniture is optional
- Charging station location must be defined

## Important Constraints
- **Docker Mandatory**: Everything must run inside a single Docker image
- **Ubuntu 22.04**: Required base OS in container
- **ROS 2 Humble**: Required ROS distribution
- **slam_toolbox**: Mandatory SLAM package (no alternatives)
- **Nav2**: Mandatory navigation stack
- **Coverage Planner**: Must use Nav2-compatible coverage planner plugin
- **RViz Commands**: Start/Stop Cleaning must be triggerable from RViz
- **Deadline**: Presentation 29-30 Dec 2025, Report due 04 Jan 2026

## External Dependencies

### ROS 2 Packages (apt)
- `ros-humble-slam-toolbox`
- `ros-humble-navigation2`
- `ros-humble-nav2-bringup`
- `ros-humble-robot-state-publisher`
- `ros-humble-joint-state-publisher`
- `ros-humble-xacro`
- `ros-humble-rviz2`
- `ros-humble-tf2-ros`
- `ros-humble-tf2-tools`

### Gazebo Packages
- `ros-humble-ros-gz` (Gazebo Garden/Harmonic bridge)
- `ros-humble-gz-ros2-control` (if using ros2_control)

### Coverage Planner
- `opennav_coverage` or similar Nav2-compatible coverage planner
- May require building from source

### Display/GUI
- X11 forwarding or similar for GUI applications in Docker
- Host must have display server running
