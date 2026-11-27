import os
import time
import unittest
from importlib.util import find_spec
from unittest.mock import patch

import pygame

from fake_controller import FakeController
from xarm_toolkit import ArmController


@unittest.skipUnless(find_spec("rclpy") and find_spec("xarm_ros2_node"), "Build and source the ROS 2 workspace first.")
class TestROSIntegration(unittest.TestCase):
    """Check transport through the actual ROS nodes using a fake arm."""

    def test_click_reaches_arm_through_ros(self):
        import rclpy
        from geometry_msgs.msg import Point
        from xarm_ros2_node.click_publisher import ClickPublisher
        from xarm_ros2_node.xarm_node import XArmNode

        with patch.dict(os.environ, {"SDL_VIDEODRIVER": "dummy", "SDL_AUDIODRIVER": "dummy"}):
            topic = f"test_target_xy_{os.getpid()}"
            rclpy.init(args=["--ros-args", "-p", f"topic:={topic}"])
            self.addCleanup(rclpy.try_shutdown)
            driver = FakeController()
            with patch("xarm_ros2_node.xarm_node.ArmController", return_value=ArmController(driver)):
                arm_node = XArmNode()
            self.addCleanup(arm_node.destroy_node)
            click_node = ClickPublisher()
            self.addCleanup(click_node.destroy_node)
            monitor = rclpy.create_node("test_target_monitor")
            self.addCleanup(monitor.destroy_node)
            received = []
            monitor.create_subscription(Point, topic, received.append, 10)

            deadline = time.monotonic() + 5.0
            while click_node.count_subscribers(topic) < 2 and time.monotonic() < deadline:
                rclpy.spin_once(click_node, timeout_sec=0.05)
            self.assertEqual(click_node.count_subscribers(topic), 2)

            pygame.init()
            pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(600, 150)))
            click_node.publish_next()

            deadline = time.monotonic() + 5.0
            while (not received or not driver.moves) and time.monotonic() < deadline:
                rclpy.spin_once(monitor, timeout_sec=0.05)
                rclpy.spin_once(arm_node, timeout_sec=0.05)

            self.assertEqual([(point.x, point.y, point.z) for point in received], [(600.0, 150.0, 0.0)])
            self.assertEqual(driver.moves, [([(6, 550), (5, 460)], 500, False)])
