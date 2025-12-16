#!/usr/bin/env python3
"""
Cleaning Controller for HomeCleanerBot

Simple node to listen for start/stop cleaning triggers from RViz or topics.
Provides an easy interface for the user to control the cleaning robot.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Empty
from std_srvs.srv import Trigger


class CleaningController(Node):
    def __init__(self):
        super().__init__('cleaning_controller')
        
        # Topic subscribers for easy triggering
        self.start_sub = self.create_subscription(
            Empty, 'cleaning/start', self.start_callback, 10)
        self.stop_sub = self.create_subscription(
            Empty, 'cleaning/stop', self.stop_callback, 10)
        
        # Service clients to behavior manager
        self.start_client = self.create_client(Trigger, 'start_cleaning')
        self.stop_client = self.create_client(Trigger, 'stop_cleaning')
        
        # Status publisher
        self.status_pub = self.create_publisher(String, 'cleaning/status', 10)
        
        # State subscriber
        self.state_sub = self.create_subscription(
            String, 'robot_state', self.state_callback, 10)
        
        self.get_logger().info('Cleaning Controller initialized')
        self.get_logger().info('To start cleaning: ros2 topic pub --once /cleaning/start std_msgs/Empty')
        self.get_logger().info('To stop cleaning: ros2 topic pub --once /cleaning/stop std_msgs/Empty')
    
    def start_callback(self, msg):
        """Handle start cleaning trigger."""
        self.get_logger().info('Start cleaning triggered')
        
        if not self.start_client.wait_for_service(timeout_sec=2.0):
            self.get_logger().error('Start cleaning service not available')
            return
        
        future = self.start_client.call_async(Trigger.Request())
        future.add_done_callback(self.start_response_callback)
    
    def start_response_callback(self, future):
        """Handle start cleaning response."""
        try:
            response = future.result()
            if response.success:
                self.get_logger().info(f'Cleaning started: {response.message}')
            else:
                self.get_logger().warn(f'Failed to start: {response.message}')
        except Exception as e:
            self.get_logger().error(f'Service call failed: {e}')
    
    def stop_callback(self, msg):
        """Handle stop cleaning trigger."""
        self.get_logger().info('Stop cleaning triggered')
        
        if not self.stop_client.wait_for_service(timeout_sec=2.0):
            self.get_logger().error('Stop cleaning service not available')
            return
        
        future = self.stop_client.call_async(Trigger.Request())
        future.add_done_callback(self.stop_response_callback)
    
    def stop_response_callback(self, future):
        """Handle stop cleaning response."""
        try:
            response = future.result()
            if response.success:
                self.get_logger().info(f'Cleaning stopped: {response.message}')
            else:
                self.get_logger().warn(f'Failed to stop: {response.message}')
        except Exception as e:
            self.get_logger().error(f'Service call failed: {e}')
    
    def state_callback(self, msg):
        """Forward state to status topic."""
        self.status_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = CleaningController()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
