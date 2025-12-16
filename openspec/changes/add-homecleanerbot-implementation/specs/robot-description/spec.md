## ADDED Requirements

### Requirement: Robot Physical Model
The system SHALL provide a differential drive robot model defined in URDF/Xacro format with a circular chassis approximately 0.35m in diameter.

#### Scenario: Robot spawns in Gazebo
- **WHEN** the simulation is launched
- **THEN** the robot model appears in the Gazebo world at the specified spawn position

### Requirement: Differential Drive Mobility
The system SHALL implement differential drive locomotion with two powered wheels and one or more caster wheels for stability.

#### Scenario: Robot responds to velocity commands
- **WHEN** a Twist message is published to `/cmd_vel`
- **THEN** the robot moves according to the linear and angular velocities specified

#### Scenario: Robot can rotate in place
- **WHEN** a Twist message with zero linear velocity and non-zero angular velocity is published
- **THEN** the robot rotates in place without translational movement

### Requirement: LiDAR Sensor
The system SHALL include a 2D LiDAR sensor capable of 360-degree scanning for obstacle detection and SLAM.

#### Scenario: LiDAR publishes scan data
- **WHEN** the simulation is running
- **THEN** LaserScan messages are published to `/scan` topic at the configured rate

#### Scenario: LiDAR detects obstacles
- **WHEN** an obstacle is within the LiDAR's range
- **THEN** the corresponding scan points reflect the obstacle's distance

### Requirement: TF Frame Configuration
The system SHALL publish correct TF transforms for all robot frames including base_link, base_footprint, and sensor frames.

#### Scenario: TF tree is complete
- **WHEN** the robot is spawned
- **THEN** `tf2_tools view_frames` shows a complete transform tree from odom to all sensor frames
