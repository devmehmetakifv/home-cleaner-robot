import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, GroupAction
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node, PushRosNamespace
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    """
    Launch file for MAPPING MODE (first run).
    
    This launches:
    - Gazebo simulation with home world
    - Robot description (URDF)
    - SLAM toolbox for mapping
    - RViz for visualization
    - Teleop keyboard for manual control
    
    Usage:
        ros2 launch homecleanerbot_bringup mapping.launch.py
    
    After exploring, save the map:
        ros2 service call /save_map std_srvs/srv/Trigger
    """
    
    # Get package directories
    pkg_bringup = get_package_share_directory('homecleanerbot_bringup')
    pkg_description = get_package_share_directory('homecleanerbot_description')
    pkg_gazebo = get_package_share_directory('homecleanerbot_gazebo')
    pkg_slam = get_package_share_directory('homecleanerbot_slam')
    
    # Launch configurations
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # Include robot description
    robot_description = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_description, 'launch', 'robot_description.launch.py')
        )
    )
    
    # Include Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo, 'launch', 'gazebo.launch.py')
        )
    )
    
    # Include SLAM
    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_slam, 'launch', 'slam.launch.py')
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )
    
    # RViz
    rviz_config = os.path.join(pkg_bringup, 'rviz', 'mapping.rviz')
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': use_sim_time}],
        output='screen'
    )
    
    # Teleop keyboard (for manual exploration)
    teleop = Node(
        package='teleop_twist_keyboard',
        executable='teleop_twist_keyboard',
        name='teleop',
        prefix='xterm -e',
        output='screen',
        remappings=[('/cmd_vel', '/cmd_vel')]
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        robot_description,
        gazebo,
        slam,
        rviz,
        teleop,
    ])
