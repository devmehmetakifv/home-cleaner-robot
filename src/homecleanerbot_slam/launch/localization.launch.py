import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Get package directory
    pkg_slam = get_package_share_directory('homecleanerbot_slam')
    
    # Declare arguments
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map_file = LaunchConfiguration('map_file', 
        default='/home/ros2_ws/maps/home_map.yaml')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    declare_map_file = DeclareLaunchArgument(
        'map_file',
        default_value='/home/ros2_ws/maps/home_map.yaml',
        description='Full path to the map yaml file'
    )
    
    # Localization params
    localization_params = os.path.join(pkg_slam, 'config', 'localization_params.yaml')
    
    # SLAM Toolbox Node (Localization mode)
    slam_toolbox_node = Node(
        package='slam_toolbox',
        executable='localization_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            localization_params,
            {'use_sim_time': use_sim_time}
        ],
    )
    
    # Map Server
    map_server_node = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'yaml_filename': map_file
        }]
    )
    
    # Lifecycle manager for map server
    lifecycle_manager = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_localization',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'autostart': True,
            'node_names': ['map_server']
        }]
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        declare_map_file,
        map_server_node,
        lifecycle_manager,
        slam_toolbox_node,
    ])
