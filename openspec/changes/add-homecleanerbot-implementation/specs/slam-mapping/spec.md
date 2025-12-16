## ADDED Requirements

### Requirement: SLAM Map Generation
The system SHALL use slam_toolbox to generate an occupancy grid map of the home environment during the mapping phase.

#### Scenario: Map builds during exploration
- **WHEN** the robot moves through the environment with SLAM active
- **THEN** the occupancy grid map grows to include newly observed areas

#### Scenario: Map shows walls and obstacles
- **WHEN** the robot has explored the entire home
- **THEN** the generated map accurately represents walls and obstacles as occupied cells

### Requirement: Map Persistence
The system SHALL save the generated map to disk in standard format (YAML + PGM) for use in subsequent runs.

#### Scenario: Map is saved successfully
- **WHEN** the map save command is issued
- **THEN** map files are written to the configured directory

#### Scenario: Saved map can be loaded
- **WHEN** the system starts in cleaning mode
- **THEN** the previously saved map is loaded and available for navigation

### Requirement: Online Async SLAM Mode
The system SHALL run slam_toolbox in online asynchronous mode for real-time mapping during robot exploration.

#### Scenario: SLAM runs in real-time
- **WHEN** the robot is exploring
- **THEN** map updates appear in RViz with minimal delay

### Requirement: Localization Mode
The system SHALL support running slam_toolbox in localization-only mode when using a pre-saved map.

#### Scenario: Robot localizes on saved map
- **WHEN** the system loads a saved map
- **THEN** the robot can determine its position on the map using LiDAR data
