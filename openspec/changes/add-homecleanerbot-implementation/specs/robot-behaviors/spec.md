## ADDED Requirements

### Requirement: Mapping Behavior
The system SHALL support a mapping mode where the robot explores the environment and generates a map that is saved upon completion.

#### Scenario: Mapping mode starts
- **WHEN** the system is launched in mapping mode
- **THEN** SLAM is active and the robot can be controlled to explore

#### Scenario: Map is saved after exploration
- **WHEN** mapping is complete and save is triggered
- **THEN** the map is saved to the configured location

### Requirement: Cleaning Behavior
The system SHALL support a cleaning mode where the robot executes coverage-based cleaning of the entire home.

#### Scenario: Cleaning starts on command
- **WHEN** "Start Cleaning" command is received
- **THEN** the robot begins executing the coverage plan

#### Scenario: Cleaning covers all areas
- **WHEN** cleaning is in progress
- **THEN** the robot navigates through all accessible areas per the coverage plan

### Requirement: Docking Behavior
The system SHALL support a docking mode where the robot returns to the charging station.

#### Scenario: Robot returns to charger after cleaning
- **WHEN** coverage cleaning is complete
- **THEN** the robot navigates to the charging station location

#### Scenario: Robot returns to charger on stop command
- **WHEN** "Stop Cleaning" command is received during cleaning
- **THEN** the robot stops cleaning and navigates to the charging station

### Requirement: Idle State
The system SHALL have an idle state where the robot remains stationary at the charging station waiting for commands.

#### Scenario: Robot waits at dock
- **WHEN** the robot has completed docking
- **THEN** the robot remains stationary until a new command is received

### Requirement: State Machine Management
The system SHALL manage robot behavior through a state machine with transitions between IDLE, MAPPING, CLEANING, and DOCKING states.

#### Scenario: Valid state transitions
- **WHEN** a trigger event occurs
- **THEN** the robot transitions to the appropriate state

#### Scenario: Invalid commands are rejected
- **WHEN** a command is not valid for the current state
- **THEN** the command is ignored and the robot remains in the current state
