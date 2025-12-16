# Implementation Tasks

## 1. Docker Environment Setup
- [x] 1.1 Create Dockerfile with Ubuntu 22.04 base
- [x] 1.2 Install ROS 2 Humble packages
- [x] 1.3 Install Gazebo (Garden or Harmonic)
- [x] 1.4 Install slam_toolbox, Nav2, and dependencies
- [x] 1.5 Configure X11 forwarding for GUI
- [x] 1.6 Create entrypoint script
- [ ] 1.7 Test docker build and run

## 2. ROS 2 Workspace Structure
- [x] 2.1 Create workspace directory structure
- [x] 2.2 Create `homecleanerbot_description` package
- [x] 2.3 Create `homecleanerbot_gazebo` package
- [x] 2.4 Create `homecleanerbot_slam` package
- [x] 2.5 Create `homecleanerbot_navigation` package
- [x] 2.6 Create `homecleanerbot_behaviors` package
- [x] 2.7 Create `homecleanerbot_bringup` package

## 3. Robot Description (URDF)
- [x] 3.1 Create base robot URDF with chassis
- [x] 3.2 Add differential drive wheels
- [x] 3.3 Add caster wheel(s)
- [x] 3.4 Add LiDAR sensor with Gazebo plugin
- [x] 3.5 Add IMU sensor (optional) - Skipped, not required
- [x] 3.6 Configure TF frames (base_link, base_footprint, laser_frame)
- [x] 3.7 Add Gazebo differential drive plugin
- [ ] 3.8 Test robot spawning in Gazebo

## 4. Home Environment (World File)
- [x] 4.1 Design 2+1 floor plan layout
- [x] 4.2 Create walls in SDF format
- [x] 4.3 Add charging station model
- [x] 4.4 Add ground plane with texture
- [x] 4.5 Add lighting
- [x] 4.6 (Optional) Add furniture models - Skipped for simplicity
- [x] 4.7 Create world launch file
- [ ] 4.8 Test world loading in Gazebo

## 5. SLAM Configuration (slam_toolbox)
- [x] 5.1 Create slam_toolbox params file
- [x] 5.2 Configure online async SLAM mode
- [x] 5.3 Create SLAM launch file
- [x] 5.4 Implement map saving service call
- [x] 5.5 Create mapping mode launch configuration
- [ ] 5.6 Test mapping with teleop
- [ ] 5.7 Verify map quality and saving

## 6. Nav2 Configuration
- [x] 6.1 Create Nav2 params file
- [x] 6.2 Configure global costmap
- [x] 6.3 Configure local costmap
- [x] 6.4 Select and configure global planner (NavFn or Smac)
- [x] 6.5 Select and configure local controller (DWB or MPPI)
- [x] 6.6 Configure behavior server (recovery behaviors)
- [x] 6.7 Create navigation launch file
- [ ] 6.8 Test point-to-point navigation

## 7. Coverage Planner Integration
- [x] 7.1 Research and select coverage planner (opennav_coverage)
- [x] 7.2 Install/build coverage planner package
- [x] 7.3 Configure coverage planner params
- [x] 7.4 Create coverage zone definition
- [x] 7.5 Integrate with Nav2 behavior tree
- [x] 7.6 Create coverage planning launch file
- [ ] 7.7 Test full coverage path generation
- [x] 7.8 Document planner selection justification

## 8. Robot Behaviors
- [x] 8.1 Create behavior state machine node
- [x] 8.2 Implement MAPPING state (explore + save map)
- [x] 8.3 Implement CLEANING state (coverage execution)
- [x] 8.4 Implement DOCKING state (return to charger)
- [x] 8.5 Implement IDLE state
- [x] 8.6 Add state transition logic
- [x] 8.7 Create behavior launch file
- [ ] 8.8 Test all state transitions

## 9. RViz Interface
- [x] 9.1 Create custom RViz config file
- [x] 9.2 Add map display
- [x] 9.3 Add robot model display
- [x] 9.4 Add laser scan display
- [x] 9.5 Add path displays (global/local)
- [x] 9.6 Create "Start Cleaning" panel/button - Via topic/service
- [x] 9.7 Create "Stop Cleaning" panel/button - Via topic/service
- [x] 9.8 Document RViz interaction method

## 10. Launch Files & Integration
- [x] 10.1 Create `mapping.launch.py` (first run mode)
- [x] 10.2 Create `cleaning.launch.py` (cleaning with saved map)
- [x] 10.3 Create `simulation.launch.py` (full bringup)
- [x] 10.4 Create entrypoint launch file for Docker
- [ ] 10.5 Test end-to-end workflow

## 11. Testing & Validation
- [ ] 11.1 Test complete mapping workflow
- [ ] 11.2 Test map loading on subsequent runs
- [ ] 11.3 Test coverage cleaning workflow
- [ ] 11.4 Test docking behavior
- [ ] 11.5 Test Start/Stop commands from RViz
- [ ] 11.6 Verify Docker build from clean state
- [ ] 11.7 Verify Docker run works correctly

## 12. Documentation
- [x] 12.1 Create README.md with usage instructions
- [x] 12.2 Document Docker build/run commands
- [x] 12.3 Document RViz interaction
- [x] 12.4 Prepare content for project report
