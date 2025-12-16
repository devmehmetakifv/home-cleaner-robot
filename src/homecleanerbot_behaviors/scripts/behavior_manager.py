#!/usr/bin/env python3
"""
Behavior Manager for HomeCleanerBot

Manages robot states: IDLE, MAPPING, CLEANING, DOCKING
Handles transitions between states and coordinates with other nodes.
"""

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from std_msgs.msg import String, Bool, Empty
from std_srvs.srv import Trigger, SetBool
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Odometry
from nav2_msgs.action import NavigateToPose
from slam_toolbox.srv import SaveMap, SerializePoseGraph
import math
from enum import Enum


class RobotState(Enum):
    IDLE = "IDLE"
    MAPPING = "MAPPING"
    CLEANING = "CLEANING"
    DOCKING = "DOCKING"


class BehaviorManager(Node):
    def __init__(self):
        super().__init__('behavior_manager')
        
        # Parameters
        self.declare_parameter('docking_x', 1.0)
        self.declare_parameter('docking_y', 5.0)
        self.declare_parameter('docking_yaw', 0.0)
        self.declare_parameter('map_save_path', '/home/ros2_ws/maps/home_map')
        
        self.docking_x = self.get_parameter('docking_x').value
        self.docking_y = self.get_parameter('docking_y').value
        self.docking_yaw = self.get_parameter('docking_yaw').value
        self.map_save_path = self.get_parameter('map_save_path').value
        
        # State
        self.current_state = RobotState.IDLE
        self.robot_pose = None
        
        # Publishers
        self.state_pub = self.create_publisher(String, 'robot_state', 10)
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        
        # Subscribers
        self.odom_sub = self.create_subscription(
            Odometry, 'odom', self.odom_callback, 10)
        self.coverage_status_sub = self.create_subscription(
            String, 'coverage_status', self.coverage_status_callback, 10)
        
        # Topic-based control (alternative to services)
        self.start_cleaning_topic_sub = self.create_subscription(
            Empty, 'cleaning/start', self.start_cleaning_topic_callback, 10)
        self.stop_cleaning_topic_sub = self.create_subscription(
            Empty, 'cleaning/stop', self.stop_cleaning_topic_callback, 10)
        
        # Services (provided)
        self.start_cleaning_srv = self.create_service(
            Trigger, 'start_cleaning', self.start_cleaning_callback)
        self.stop_cleaning_srv = self.create_service(
            Trigger, 'stop_cleaning', self.stop_cleaning_callback)
        self.start_mapping_srv = self.create_service(
            Trigger, 'start_mapping', self.start_mapping_callback)
        self.save_map_srv = self.create_service(
            Trigger, 'save_map', self.save_map_callback)
        self.get_state_srv = self.create_service(
            Trigger, 'get_robot_state', self.get_state_callback)
        
        # Service clients
        self.coverage_start_client = self.create_client(Trigger, 'start_coverage')
        self.coverage_stop_client = self.create_client(Trigger, 'stop_coverage')
        self.slam_save_map_client = self.create_client(SaveMap, '/slam_toolbox/save_map')
        
        # Action clients
        self.nav_to_pose_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        
        # Timer for state publishing
        self.state_timer = self.create_timer(1.0, self.publish_state)
        
        self.get_logger().info('Behavior Manager initialized')
        self.get_logger().info(f'Docking station: x={self.docking_x}, y={self.docking_y}')
    
    def odom_callback(self, msg):
        """Store current robot pose from odometry."""
        self.robot_pose = msg.pose.pose
    
    def start_cleaning_topic_callback(self, msg):
        """Handle start cleaning from topic."""
        self.get_logger().info('Received start cleaning command via topic')
        if self.current_state != RobotState.IDLE:
            self.get_logger().warn(f'Cannot start cleaning from state: {self.current_state.value}')
            return
        
        # Start coverage directly
        self.set_state(RobotState.CLEANING)
        self.get_logger().info('Cleaning started!')
        
        # Try to call coverage service if available
        if self.coverage_start_client.wait_for_service(timeout_sec=1.0):
            future = self.coverage_start_client.call_async(Trigger.Request())
            self.get_logger().info('Coverage planner service called')
        else:
            self.get_logger().warn('Coverage service not available, state set to CLEANING')
    
    def stop_cleaning_topic_callback(self, msg):
        """Handle stop cleaning from topic."""
        self.get_logger().info('Received stop cleaning command via topic')
        if self.current_state != RobotState.CLEANING:
            self.get_logger().warn(f'Not currently cleaning (state: {self.current_state.value})')
            return
        
        # Stop robot
        self.stop_robot()
        
        # Try to call coverage stop service
        if self.coverage_stop_client.wait_for_service(timeout_sec=1.0):
            self.coverage_stop_client.call_async(Trigger.Request())
        
        self.set_state(RobotState.DOCKING)
        self.get_logger().info('Cleaning stopped, returning to dock')
        self.return_to_dock()
    
    def coverage_status_callback(self, msg):
        """Handle coverage status updates."""
        status = msg.data
        self.get_logger().info(f'Coverage status: {status}')
        
        if status == 'DOCKING':
            self.set_state(RobotState.DOCKING)
        elif status == 'IDLE':
            self.set_state(RobotState.IDLE)
        elif status == 'CLEANING':
            self.set_state(RobotState.CLEANING)
    
    def set_state(self, new_state):
        """Set the robot state and log the transition."""
        if self.current_state != new_state:
            self.get_logger().info(f'State transition: {self.current_state.value} -> {new_state.value}')
            self.current_state = new_state
            self.publish_state()
    
    def publish_state(self):
        """Publish current robot state."""
        msg = String()
        msg.data = self.current_state.value
        self.state_pub.publish(msg)
    
    def start_cleaning_callback(self, request, response):
        """Handle start cleaning request."""
        if self.current_state != RobotState.IDLE:
            response.success = False
            response.message = f'Cannot start cleaning from state: {self.current_state.value}'
            return response
        
        # Wait for coverage service
        if not self.coverage_start_client.wait_for_service(timeout_sec=2.0):
            response.success = False
            response.message = 'Coverage service not available'
            return response
        
        # Call coverage start service
        future = self.coverage_start_client.call_async(Trigger.Request())
        rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        
        if future.result() is not None and future.result().success:
            self.set_state(RobotState.CLEANING)
            response.success = True
            response.message = 'Cleaning started'
        else:
            response.success = False
            response.message = 'Failed to start coverage'
        
        return response
    
    def stop_cleaning_callback(self, request, response):
        """Handle stop cleaning request."""
        if self.current_state != RobotState.CLEANING:
            response.success = False
            response.message = f'Not currently cleaning (state: {self.current_state.value})'
            return response
        
        # Stop robot immediately
        self.stop_robot()
        
        # Call coverage stop service
        if self.coverage_stop_client.wait_for_service(timeout_sec=2.0):
            future = self.coverage_stop_client.call_async(Trigger.Request())
            rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        
        self.set_state(RobotState.DOCKING)
        self.return_to_dock()
        
        response.success = True
        response.message = 'Cleaning stopped, returning to dock'
        return response
    
    def start_mapping_callback(self, request, response):
        """Handle start mapping request."""
        if self.current_state != RobotState.IDLE:
            response.success = False
            response.message = f'Cannot start mapping from state: {self.current_state.value}'
            return response
        
        self.set_state(RobotState.MAPPING)
        response.success = True
        response.message = 'Mapping mode started. Use teleop to explore.'
        return response
    
    def save_map_callback(self, request, response):
        """Handle map save request."""
        if self.current_state != RobotState.MAPPING:
            response.success = False
            response.message = f'Not in mapping mode (state: {self.current_state.value})'
            return response
        
        # Wait for SLAM save map service
        if not self.slam_save_map_client.wait_for_service(timeout_sec=5.0):
            response.success = False
            response.message = 'SLAM save map service not available'
            return response
        
        # Create save map request
        save_request = SaveMap.Request()
        save_request.name.data = self.map_save_path
        
        future = self.slam_save_map_client.call_async(save_request)
        rclpy.spin_until_future_complete(self, future, timeout_sec=10.0)
        
        if future.result() is not None:
            self.set_state(RobotState.IDLE)
            response.success = True
            response.message = f'Map saved to {self.map_save_path}'
            self.get_logger().info(f'Map saved to {self.map_save_path}')
        else:
            response.success = False
            response.message = 'Failed to save map'
        
        return response
    
    def get_state_callback(self, request, response):
        """Return current robot state."""
        response.success = True
        response.message = self.current_state.value
        return response
    
    def stop_robot(self):
        """Send zero velocity to stop the robot."""
        twist = Twist()
        self.cmd_vel_pub.publish(twist)
    
    def return_to_dock(self):
        """Navigate back to the charging station."""
        if not self.nav_to_pose_client.wait_for_server(timeout_sec=5.0):
            self.get_logger().error('NavigateToPose action server not available')
            return
        
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = self.docking_x
        goal_msg.pose.pose.position.y = self.docking_y
        goal_msg.pose.pose.orientation.z = math.sin(self.docking_yaw / 2)
        goal_msg.pose.pose.orientation.w = math.cos(self.docking_yaw / 2)
        
        self.get_logger().info(f'Navigating to dock: ({self.docking_x}, {self.docking_y})')
        
        send_goal_future = self.nav_to_pose_client.send_goal_async(goal_msg)
        send_goal_future.add_done_callback(self.dock_goal_response_callback)
    
    def dock_goal_response_callback(self, future):
        """Handle docking goal response."""
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Docking goal rejected')
            self.set_state(RobotState.IDLE)
            return
        
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.dock_result_callback)
    
    def dock_result_callback(self, future):
        """Handle docking completion."""
        self.get_logger().info('Successfully docked at charging station')
        self.set_state(RobotState.IDLE)
    
    def calculate_distance_to_dock(self):
        """Calculate distance from current position to dock."""
        if self.robot_pose is None:
            return float('inf')
        
        dx = self.docking_x - self.robot_pose.position.x
        dy = self.docking_y - self.robot_pose.position.y
        return math.sqrt(dx*dx + dy*dy)


def main(args=None):
    rclpy.init(args=args)
    node = BehaviorManager()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
