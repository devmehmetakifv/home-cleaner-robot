## ADDED Requirements

### Requirement: Single Docker Image
The system SHALL be packaged as a single Docker image that can be built with `docker build -t homecleanerbot .`

#### Scenario: Docker build succeeds
- **WHEN** `docker build -t homecleanerbot .` is executed
- **THEN** the image builds successfully without errors

### Requirement: Ubuntu 22.04 Base
The system SHALL use Ubuntu 22.04 (Jammy) as the base operating system inside the Docker container.

#### Scenario: Container runs Ubuntu 22.04
- **WHEN** the container is running
- **THEN** `lsb_release -a` shows Ubuntu 22.04

### Requirement: ROS 2 Humble Environment
The system SHALL include a complete ROS 2 Humble installation with all required packages.

#### Scenario: ROS 2 commands work
- **WHEN** inside the container
- **THEN** `ros2 --version` shows ROS 2 Humble

### Requirement: Gazebo Simulation Support
The system SHALL include Gazebo Garden or Harmonic with ROS 2 integration packages.

#### Scenario: Gazebo launches
- **WHEN** the simulation launch file is executed
- **THEN** the Gazebo simulator starts with the home world

### Requirement: GUI Display Support
The system SHALL support X11 forwarding to display GUI applications (Gazebo, RViz) on the host system.

#### Scenario: RViz displays on host
- **WHEN** the container is run with proper X11 configuration
- **THEN** RViz window appears on the host display

### Requirement: Container Execution
The system SHALL run the simulation automatically when the container is started with `docker run --rm homecleanerbot`

#### Scenario: Simulation starts on container run
- **WHEN** `docker run --rm homecleanerbot` is executed
- **THEN** the full simulation environment launches automatically
