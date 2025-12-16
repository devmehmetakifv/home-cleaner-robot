## ADDED Requirements

### Requirement: RViz Visualization
The system SHALL provide an RViz configuration that displays the map, robot model, laser scan, and navigation paths.

#### Scenario: RViz shows robot and map
- **WHEN** RViz is launched with the provided configuration
- **THEN** the robot model, map, and sensor data are visible

### Requirement: Start Cleaning Command
The system SHALL support a "Start Cleaning" command that can be triggered from the RViz environment.

#### Scenario: Start cleaning from RViz
- **WHEN** the user triggers the Start Cleaning command
- **THEN** the robot begins the coverage cleaning task

### Requirement: Stop Cleaning Command
The system SHALL support a "Stop Cleaning" command that can be triggered from the RViz environment to halt cleaning and initiate docking.

#### Scenario: Stop cleaning from RViz
- **WHEN** the user triggers the Stop Cleaning command during cleaning
- **THEN** the robot stops cleaning and begins returning to the charging station

### Requirement: Command Documentation
The system SHALL document the method for triggering Start/Stop commands from RViz (whether via topic publish, service call, or action).

#### Scenario: Commands are documented
- **WHEN** a user reads the documentation
- **THEN** clear instructions are provided for issuing Start/Stop commands

### Requirement: Status Visualization
The system SHALL provide visual feedback in RViz showing the robot's current state (mapping, cleaning, docking, idle).

#### Scenario: Current state is visible
- **WHEN** the robot is operating
- **THEN** the current state can be determined from RViz displays or published topics
