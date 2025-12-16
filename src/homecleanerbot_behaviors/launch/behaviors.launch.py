import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Get package directory
    pkg_behaviors = get_package_share_directory('homecleanerbot_behaviors')
    
    # Parameters file
    params_file = os.path.join(pkg_behaviors, 'config', 'behavior_params.yaml')
    
    # Use sim time argument
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # Behavior Manager Node
    behavior_manager = Node(
        package='homecleanerbot_behaviors',
        executable='behavior_manager.py',
        name='behavior_manager',
        output='screen',
        parameters=[params_file, {'use_sim_time': use_sim_time}]
    )
    
    # Coverage Path Planner Node
    coverage_planner = Node(
        package='homecleanerbot_behaviors',
        executable='coverage_planner.py',
        name='coverage_path_planner',
        output='screen',
        parameters=[params_file, {'use_sim_time': use_sim_time}]
    )
    
    # Cleaning Controller Node
    cleaning_controller = Node(
        package='homecleanerbot_behaviors',
        executable='cleaning_controller.py',
        name='cleaning_controller',
        output='screen',
        parameters=[params_file, {'use_sim_time': use_sim_time}]
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        behavior_manager,
        coverage_planner,
        cleaning_controller,
    ])
