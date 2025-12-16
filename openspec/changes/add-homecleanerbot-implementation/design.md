# Technical Design: HomeCleanerBot Implementation

## Context

This is a greenfield ROS 2 robotics project for an academic course (CSE412). The robot must:
1. Map an indoor home environment using SLAM
2. Navigate autonomously using Nav2
3. Perform coverage-based cleaning
4. Return to a charging station (docking)

**Constraints:**
- Must use Ubuntu 22.04 + ROS 2 Humble
- Must use slam_toolbox (mandatory)
- Must use Nav2 (mandatory)
- Must use a coverage planner plugin
- Everything must run in Docker
- Must be controllable from RViz

**Stakeholders:**
- Course instructors (grading)
- Team members (development)

## Goals / Non-Goals

### Goals
- Fully functional autonomous cleaning robot simulation
- Clean, modular ROS 2 package structure
- Reliable SLAM mapping and map persistence
- Complete area coverage using coverage planner
- Simple RViz-based control interface
- Single Docker image that "just works"

### Non-Goals
- Real hardware deployment
- Multi-robot coordination
- Advanced obstacle avoidance (beyond Nav2 defaults)
- Battery simulation / power management
- Cloud connectivity or remote monitoring
- Production-grade error handling

## Decisions

### D1: Simulator Selection
**Decision:** Gazebo Harmonic (preferred) or Gazebo Garden
**Rationale:** 
- Modern Gazebo (gz-sim) is the future of Gazebo
- Better integration with ROS 2 Humble via ros_gz
- Good sensor plugins available
- Assignment allows either Garden or Harmonic

### D2: Robot Design
**Decision:** Simple differential drive robot with single 2D LiDAR
**Rationale:**
- Differential drive is simple, well-supported, ideal for indoor cleaning
- 2D LiDAR is sufficient for slam_toolbox and Nav2
- Matches real cleaning robots (Roomba-style)
- Minimal complexity for course project

**Robot Specs:**
- Chassis: ~0.35m diameter circular
- Drive: 2 powered wheels + 1 caster
- Sensor: 360° 2D LiDAR (e.g., simulated RPLidar)
- Height: ~0.1m (low profile)

### D3: SLAM Configuration
**Decision:** slam_toolbox in online async mode
**Rationale:**
- Online async is best for real-time exploration
- Lower computational requirements than sync mode
- Good map quality for indoor environments
- Can serialize/deserialize maps

**Map Storage:** `~/.ros/maps/home_map.yaml` and `.pgm`

### D4: Nav2 Planner/Controller Selection
**Decision:** 
- Global Planner: NavfnPlanner (simple A* based)
- Local Controller: DWB (Dynamic Window Approach)
- Behavior Tree: Default navigate_to_pose BT

**Rationale:**
- NavFn is simple and reliable for indoor environments
- DWB is well-tested and handles differential drive well
- Default BT covers standard navigation + recovery

### D5: Coverage Planner Selection
**Decision:** opennav_coverage (Fields2Cover-based)
**Rationale:**
- Official Nav2 coverage planner plugin
- Supports boustrophedon (lawn-mower) pattern - ideal for cleaning
- Configurable swath width matches robot size
- Can define coverage zones via polygon

**Justification for Report:**
> We selected opennav_coverage because it provides industry-standard boustrophedon coverage patterns commonly used in robotic vacuum cleaners. The back-and-forth sweeping motion ensures complete area coverage with minimal overlap, making it efficient for cleaning tasks. It integrates directly with Nav2's behavior tree system.

### D6: State Machine Architecture
**Decision:** Simple Python state machine node (no SMACH/FlexBE)
**Rationale:**
- Only 4 states needed: IDLE, MAPPING, CLEANING, DOCKING
- External framework would be overkill
- Easier to understand and debug
- Faster to implement

**States:**
```
IDLE ──[start_cleaning]──> CLEANING
IDLE ──[start_mapping]──> MAPPING
MAPPING ──[map_saved]──> IDLE
CLEANING ──[coverage_complete]──> DOCKING
CLEANING ──[stop_cleaning]──> DOCKING
DOCKING ──[docked]──> IDLE
```

### D7: RViz Command Interface
**Decision:** Use RViz Publish Point / Nav2 Goal tools + custom service calls
**Rationale:**
- RViz doesn't have built-in "buttons" without plugins
- Options:
  1. Custom RViz panel plugin (complex)
  2. Use terminal commands alongside RViz (simple)
  3. Use Nav2 waypoint/goal system creatively
  
**Implementation:** 
- "Start Cleaning" → Publish to `/start_cleaning` topic or call service
- "Stop Cleaning" → Publish to `/stop_cleaning` topic or call service
- Can use `ros2 topic pub` or `ros2 service call` from terminal
- Document the commands for report

### D8: Docker Architecture
**Decision:** Single-stage Dockerfile with all dependencies
**Rationale:**
- Simplicity over optimization for academic project
- All-in-one image is easier to distribute
- No need for multi-stage build complexity

**Base Image:** `ros:humble-ros-base-jammy`

**Layers:**
1. ROS 2 Humble base
2. Gazebo installation
3. Nav2 + slam_toolbox packages
4. Workspace source code
5. Build workspace
6. Entrypoint script

### D9: Home Layout Design
**Decision:** Simple 2+1 apartment (~8m x 6m)
**Layout:**
```
┌─────────────────────────────────────┐
│           Living Room               │
│                                     │
│    ┌─────────┐                      │
│    │Charging │                      │
│    │ Station │                      │
│    └─────────┘                      │
├──────────┬──────────────────────────┤
│          │         │                │
│ Bedroom1 │   Hall  │   Bedroom2     │
│          │         │                │
│          │         │                │
└──────────┴─────────┴────────────────┘
```

**Rationale:**
- Simple rectangular rooms are easy to cover
- Clear pathways between rooms
- Charging station in accessible location
- No furniture initially (can add later)

## Risks / Trade-offs

| Risk | Impact | Mitigation |
|------|--------|------------|
| Coverage planner not available in apt | Build failure | Build from source, document steps |
| X11 forwarding issues in Docker | No GUI | Provide fallback instructions, test on multiple hosts |
| SLAM map quality poor | Navigation fails | Tune params, manual driving during mapping |
| Coverage zones hard to define | Incomplete cleaning | Use simple rectangular polygons |
| Docker image too large | Slow builds | Accept for academic project, use .dockerignore |

## Migration Plan
N/A - Greenfield project

## Open Questions
1. ~~Which coverage planner to use?~~ → Decided: opennav_coverage
2. Should we add furniture to the world? → Optional, start without
3. Autonomous exploration for mapping or manual teleop? → Start with teleop, add explore_lite if time permits
