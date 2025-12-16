import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    """
    Full simulation bringup for HomeCleanerBot.
    
    This is the main entry point that can launch either mapping or cleaning mode.
    
    Usage:
        # For mapping (first run):
        ros2 launch homecleanerbot_bringup simulation.launch.py mode:=mapping
        
        # For cleaning (with saved map):
        ros2 launch homecleanerbot_bringup simulation.launch.py mode:=cleaning
    """
    
    # Get package directories
    pkg_bringup = get_package_share_directory('homecleanerbot_bringup')
    
    # Launch configurations
    mode = LaunchConfiguration('mode', default='mapping')
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map_file = LaunchConfiguration('map', default='/home/ros2_ws/maps/home_map.yaml')
    
    declare_mode = DeclareLaunchArgument(
        'mode',
        default_value='mapping',
        description='Operation mode: mapping or cleaning',
        choices=['mapping', 'cleaning']
    )
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    declare_map = DeclareLaunchArgument(
        'map',
        default_value='/home/ros2_ws/maps/home_map.yaml',
        description='Full path to map yaml file (for cleaning mode)'
    )
    
    # Note: This is a simplified version. In practice, you would use
    # LaunchConfiguration conditions to select between mapping and cleaning.
    # For simplicity, use the dedicated launch files:
    # - mapping.launch.py for first run
    # - cleaning.launch.py for subsequent runs
    
    # Default to mapping mode
    mapping = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_bringup, 'launch', 'mapping.launch.py')
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items()
    )
    
    return LaunchDescription([
        declare_mode,
        declare_use_sim_time,
        declare_map,
        mapping,
    ])
