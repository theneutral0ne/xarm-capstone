import rclpy
from geometry_msgs.msg import Point
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from xarm_toolkit import ArmController


class XArmNode(Node):
    """Take target points from ROS 2 and forward them to the arm toolkit."""

    def __init__(self) -> None:
        """Open the arm and subscribe to the target topic."""
        super().__init__("xarm_node")
        try:
            topic = self.declare_parameter("topic", "target_xy").value
            self._duration_ms = self.declare_parameter("duration_ms", 500).value
            self.create_subscription(Point, topic, self._receive_target, 10)
            self._arm = ArmController()
        except Exception:
            super().destroy_node()
            raise

    def _receive_target(self, msg: Point) -> None:
        """Use the same point_at call as the scripts."""
        try:
            self._arm.point_at(msg.x, msg.y, self._duration_ms)
        except ValueError as error:
            self.get_logger().warning(str(error))

    def destroy_node(self) -> bool:
        """Close the arm and destroy the node."""
        try:
            self._arm.close()
        finally:
            destroyed = super().destroy_node()

        return destroyed


def main(args=None) -> None:
    """Run the arm subscriber until ROS shuts down."""
    rclpy.init(args=args)
    node = None
    try:
        node = XArmNode()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
