## ADDED Requirements

### Requirement: Nav2 Stack Configuration
The system SHALL configure and run the full Nav2 navigation stack including planner server, controller server, behavior server, and BT navigator.

#### Scenario: Nav2 nodes start successfully
- **WHEN** the navigation launch file is executed
- **THEN** all Nav2 lifecycle nodes transition to the active state

### Requirement: Global Path Planning
The system SHALL compute collision-free global paths from the robot's current position to goal positions using the configured global planner.

#### Scenario: Path is computed to goal
- **WHEN** a navigation goal is sent
- **THEN** a global path is published that avoids known obstacles

### Requirement: Local Trajectory Control
The system SHALL execute the global path using a local controller that generates velocity commands while avoiding dynamic obstacles.

#### Scenario: Robot follows planned path
- **WHEN** a global path exists
- **THEN** the robot moves along the path while adjusting for local conditions

#### Scenario: Robot avoids unexpected obstacles
- **WHEN** an obstacle appears in the robot's path
- **THEN** the local controller adjusts the trajectory to avoid collision

### Requirement: Costmap Configuration
The system SHALL maintain global and local costmaps that represent obstacles with appropriate inflation for safe navigation.

#### Scenario: Walls appear in costmap
- **WHEN** the map is loaded
- **THEN** walls are marked as lethal obstacles in the global costmap

#### Scenario: Inflation layer provides clearance
- **WHEN** planning paths
- **THEN** the robot maintains a safe distance from obstacles due to inflation

### Requirement: Recovery Behaviors
The system SHALL execute recovery behaviors (spin, backup, wait) when the robot becomes stuck or cannot find a valid path.

#### Scenario: Robot recovers from stuck state
- **WHEN** the robot cannot make progress
- **THEN** recovery behaviors are executed to attempt to clear the situation
