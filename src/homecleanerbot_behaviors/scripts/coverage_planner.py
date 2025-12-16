#!/usr/bin/env python3
"""
Coverage Path Generator for HomeCleanerBot

Generates boustrophedon (lawnmower) coverage paths for cleaning operations.
This is a simple implementation that creates waypoints for complete area coverage.
"""

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped, Point
from nav_msgs.msg import Path
from nav2_msgs.action import NavigateThroughPoses, NavigateToPose
from std_msgs.msg import Bool, String
from std_srvs.srv import Trigger
import math
import yaml
import os


class CoveragePathPlanner(Node):
    def __init__(self):
        super().__init__('coverage_path_planner')
        
        # Parameters
        self.declare_parameter('swath_width', 0.35)
        self.declare_parameter('overlap', 0.05)
        self.declare_parameter('docking_x', 1.0)
        self.declare_parameter('docking_y', 5.0)
        self.declare_parameter('docking_yaw', 0.0)
        
        self.swath_width = self.get_parameter('swath_width').value
        self.overlap = self.get_parameter('overlap').value
        self.docking_x = self.get_parameter('docking_x').value
        self.docking_y = self.get_parameter('docking_y').value
        self.docking_yaw = self.get_parameter('docking_yaw').value
        
        # Coverage zones (default home layout)
        self.zones = {
            'living_room': {
                'enabled': True,
                'polygon': [[0.5, 3.5], [7.5, 3.5], [7.5, 5.5], [0.5, 5.5]]
            },
            'bedroom1': {
                'enabled': True,
                'polygon': [[0.5, 0.5], [2.0, 0.5], [2.0, 2.5], [0.5, 2.5]]
            },
            'hall': {
                'enabled': True,
                'polygon': [[3.0, 0.5], [5.0, 0.5], [5.0, 2.5], [3.0, 2.5]]
            },
            'bedroom2': {
                'enabled': True,
                'polygon': [[6.0, 0.5], [7.5, 0.5], [7.5, 2.5], [6.0, 2.5]]
            }
        }
        
        # Action clients
        self.nav_through_poses_client = ActionClient(
            self, NavigateThroughPoses, 'navigate_through_poses')
        self.nav_to_pose_client = ActionClient(
            self, NavigateToPose, 'navigate_to_pose')
        
        # Publishers
        self.coverage_path_pub = self.create_publisher(Path, 'coverage_path', 10)
        self.status_pub = self.create_publisher(String, 'coverage_status', 10)
        
        # Services
        self.start_coverage_srv = self.create_service(
            Trigger, 'start_coverage', self.start_coverage_callback)
        self.stop_coverage_srv = self.create_service(
            Trigger, 'stop_coverage', self.stop_coverage_callback)
        
        # State
        self.is_cleaning = False
        self.current_goal_handle = None
        
        self.get_logger().info('Coverage Path Planner initialized')
    
    def generate_boustrophedon_path(self, polygon):
        """Generate boustrophedon (back-and-forth) coverage path for a rectangular zone."""
        waypoints = []
        
        # Get bounding box
        x_coords = [p[0] for p in polygon]
        y_coords = [p[1] for p in polygon]
        min_x, max_x = min(x_coords), max(x_coords)
        min_y, max_y = min(y_coords), max(y_coords)
        
        # Calculate effective swath
        effective_swath = self.swath_width - self.overlap
        
        # Generate parallel lines
        y = min_y + self.swath_width / 2
        direction = 1  # 1 for left-to-right, -1 for right-to-left
        
        while y < max_y:
            if direction == 1:
                waypoints.append([min_x + 0.2, y])
                waypoints.append([max_x - 0.2, y])
            else:
                waypoints.append([max_x - 0.2, y])
                waypoints.append([min_x + 0.2, y])
            
            y += effective_swath
            direction *= -1
        
        return waypoints
    
    def generate_full_coverage_path(self):
        """Generate complete coverage path for all enabled zones."""
        all_waypoints = []
        
        # Order zones for efficient coverage
        zone_order = ['living_room', 'hall', 'bedroom1', 'bedroom2']
        
        for zone_name in zone_order:
            if zone_name in self.zones and self.zones[zone_name]['enabled']:
                zone = self.zones[zone_name]
                waypoints = self.generate_boustrophedon_path(zone['polygon'])
                all_waypoints.extend(waypoints)
                self.get_logger().info(f'Generated {len(waypoints)} waypoints for {zone_name}')
        
        return all_waypoints
    
    def waypoints_to_path(self, waypoints):
        """Convert waypoint list to ROS Path message."""
        path = Path()
        path.header.frame_id = 'map'
        path.header.stamp = self.get_clock().now().to_msg()
        
        for i, wp in enumerate(waypoints):
            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.header.stamp = self.get_clock().now().to_msg()
            pose.pose.position.x = wp[0]
            pose.pose.position.y = wp[1]
            pose.pose.position.z = 0.0
            
            # Calculate orientation towards next waypoint
            if i < len(waypoints) - 1:
                dx = waypoints[i + 1][0] - wp[0]
                dy = waypoints[i + 1][1] - wp[1]
                yaw = math.atan2(dy, dx)
            else:
                yaw = 0.0
            
            pose.pose.orientation.z = math.sin(yaw / 2)
            pose.pose.orientation.w = math.cos(yaw / 2)
            
            path.poses.append(pose)
        
        return path
    
    def start_coverage_callback(self, request, response):
        """Handle start coverage service request."""
        if self.is_cleaning:
            response.success = False
            response.message = 'Coverage already in progress'
            return response
        
        self.is_cleaning = True
        self.get_logger().info('Starting coverage cleaning...')
        
        # Generate coverage path
        waypoints = self.generate_full_coverage_path()
        
        if not waypoints:
            response.success = False
            response.message = 'No coverage waypoints generated'
            self.is_cleaning = False
            return response
        
        # Publish path for visualization
        path = self.waypoints_to_path(waypoints)
        self.coverage_path_pub.publish(path)
        
        # Start navigation
        self.execute_coverage(path.poses)
        
        response.success = True
        response.message = f'Started coverage with {len(waypoints)} waypoints'
        return response
    
    def stop_coverage_callback(self, request, response):
        """Handle stop coverage service request."""
        if not self.is_cleaning:
            response.success = False
            response.message = 'No coverage in progress'
            return response
        
        self.is_cleaning = False
        
        # Cancel current navigation
        if self.current_goal_handle is not None:
            self.current_goal_handle.cancel_goal_async()
        
        self.get_logger().info('Coverage stopped, returning to dock...')
        self.return_to_dock()
        
        response.success = True
        response.message = 'Coverage stopped'
        return response
    
    def execute_coverage(self, poses):
        """Execute coverage path using Nav2."""
        if not self.nav_through_poses_client.wait_for_server(timeout_sec=5.0):
            self.get_logger().error('NavigateThroughPoses action server not available')
            return
        
        goal_msg = NavigateThroughPoses.Goal()
        goal_msg.poses = poses
        
        self.status_pub.publish(String(data='CLEANING'))
        
        send_goal_future = self.nav_through_poses_client.send_goal_async(
            goal_msg, feedback_callback=self.coverage_feedback_callback)
        send_goal_future.add_done_callback(self.coverage_goal_response_callback)
    
    def coverage_goal_response_callback(self, future):
        """Handle coverage goal response."""
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Coverage goal rejected')
            self.is_cleaning = False
            return
        
        self.current_goal_handle = goal_handle
        self.get_logger().info('Coverage goal accepted')
        
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.coverage_result_callback)
    
    def coverage_feedback_callback(self, feedback_msg):
        """Handle coverage feedback."""
        remaining = feedback_msg.feedback.number_of_poses_remaining
        self.get_logger().info(f'Remaining waypoints: {remaining}')
    
    def coverage_result_callback(self, future):
        """Handle coverage completion."""
        result = future.result().result
        self.is_cleaning = False
        self.current_goal_handle = None
        
        self.get_logger().info('Coverage complete, returning to dock...')
        self.status_pub.publish(String(data='DOCKING'))
        self.return_to_dock()
    
    def return_to_dock(self):
        """Navigate back to charging station."""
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
        
        send_goal_future = self.nav_to_pose_client.send_goal_async(goal_msg)
        send_goal_future.add_done_callback(self.docking_goal_response_callback)
    
    def docking_goal_response_callback(self, future):
        """Handle docking goal response."""
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Docking goal rejected')
            return
        
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.docking_result_callback)
    
    def docking_result_callback(self, future):
        """Handle docking completion."""
        self.get_logger().info('Docked at charging station')
        self.status_pub.publish(String(data='IDLE'))


def main(args=None):
    rclpy.init(args=args)
    node = CoveragePathPlanner()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
