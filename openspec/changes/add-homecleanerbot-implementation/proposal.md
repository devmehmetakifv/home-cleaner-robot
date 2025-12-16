# Change: Implement HomeCleanerBot Autonomous Cleaning Robot

## Why
The CSE412 Robotics course requires a complete autonomous indoor cleaning robot simulation demonstrating SLAM, Nav2 navigation, coverage planning, and docking behaviors. This is a greenfield implementation that needs the full ROS 2 workspace, Docker environment, and all robot behaviors built from scratch.

## What Changes
- Add complete ROS 2 Humble workspace with modular package structure
- Create robot URDF with differential drive and LiDAR sensor
- Design 2+1 home layout world file with walls
- Configure slam_toolbox for mapping
- Configure Nav2 for autonomous navigation
- Integrate coverage planner for full-area cleaning
- Implement robot behavior nodes (mapping, cleaning, docking)
- Add RViz interface with Start/Stop Cleaning commands
- Create Docker environment (Ubuntu 22.04 + ROS 2 Humble + Gazebo)
- Add launch files for all operation modes

## Impact
- Affected specs: 
  - `robot-description` (new)
  - `home-environment` (new)
  - `slam-mapping` (new)
  - `navigation` (new)
  - `coverage-planning` (new)
  - `robot-behaviors` (new)
  - `docker-environment` (new)
  - `rviz-interface` (new)
- Affected code: Entire workspace (greenfield project)

## Success Criteria
1. Docker image builds successfully with `docker build -t homecleanerbot .`
2. Docker container runs and launches simulation with `docker run --rm homecleanerbot`
3. Robot can explore environment and generate map using slam_toolbox
4. Map is saved to disk and can be loaded on subsequent runs
5. Nav2 navigates robot autonomously using saved map
6. Coverage planner guides robot through entire accessible area
7. "Start Cleaning" / "Stop Cleaning" commands work from RViz
8. Robot returns to charging station (docking) when cleaning complete or stopped

## Timeline
- Presentation: December 29-30, 2025
- Report Deadline: January 4, 2026

## References
- Assignment: `assignment.txt`
- ROS 2 Humble Documentation
- Nav2 Documentation
- slam_toolbox Documentation
