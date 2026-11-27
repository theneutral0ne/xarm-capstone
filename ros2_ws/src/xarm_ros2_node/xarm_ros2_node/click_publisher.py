import rclpy
from geometry_msgs.msg import Point
from rclpy.node import Node

from xarm_toolkit.targets import TargetSelectionCancelled
from xarm_toolkit.targets.mock_click import MockClickTarget


class ClickPublisher(Node):
    """Publish an x and y point for each target selected in Pygame."""

    def __init__(self) -> None:
        """Set up the target source and publisher."""
        super().__init__("click_publisher")
        topic = self.declare_parameter("topic", "target_xy").value
        self._publisher = self.create_publisher(Point, topic, 10)
        self._source = MockClickTarget(persistent=True)

    def publish_next(self) -> None:
        """Wait for the next click and publish it.

        Raises:
            TargetSelectionCancelled: The target window was closed.
        """
        x, y = self._source.get_target()
        self._publisher.publish(Point(x=x, y=y, z=0.0))

    def destroy_node(self) -> bool:
        """Close the click window and destroy the node."""
        self._source.close()
        return super().destroy_node()


def main(args=None) -> None:
    """Run the click publisher until the window closes or ROS shuts down."""
    rclpy.init(args=args)
    node = None
    try:
        node = ClickPublisher()
        while rclpy.ok():
            node.publish_next()
    except (KeyboardInterrupt, TargetSelectionCancelled):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
