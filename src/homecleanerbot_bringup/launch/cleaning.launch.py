import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    """
    Launch file for CLEANING MODE (subsequent runs).
    
    This launches:
    - Gazebo simulation with home world
    - Robot description (URDF)
    - Map server (loads saved map)
    - Nav2 navigation stack
    - Robot behaviors (state machine, coverage planner)
    - RViz for visualization and control
    
    Usage:
        ros2 launch homecleanerbot_bringup cleaning.launch.py
    
    To start cleaning:
        ros2 topic pub --once /cleaning/start std_msgs/Empty
    
    To stop cleaning:
        ros2 topic pub --once /cleaning/stop std_msgs/Empty
    """
    
    # Get package directories
    pkg_bringup = get_package_share_directory('homecleanerbot_bringup')
    pkg_description = get_package_share_directory('homecleanerbot_description')
    pkg_gazebo = get_package_share_directory('homecleanerbot_gazebo')
    pkg_navigation = get_package_share_directory('homecleanerbot_navigation')
    pkg_behaviors = get_package_share_directory('homecleanerbot_behaviors')
    
    # Launch configurations
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map_file = LaunchConfiguration('map', default='/home/ros2_ws/maps/home_map.yaml')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    declare_map = DeclareLaunchArgument(
        'map',
        default_value='/home/ros2_ws/maps/home_map.yaml',
        description='Full path to map yaml file'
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
    
    # Include Navigation
    navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_navigation, 'launch', 'navigation.launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'map': map_file
        }.items()
    )
    
    # Include Behaviors
    behaviors = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_behaviors, 'launch', 'behaviors.launch.py')
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )
    
    # RViz
    rviz_config = os.path.join(pkg_bringup, 'rviz', 'navigation.rviz')
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': use_sim_time}],
        output='screen'
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        declare_map,
        robot_description,
        gazebo,
        navigation,
        behaviors,
        rviz,
    ])
