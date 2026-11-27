import unittest
from unittest.mock import patch

from fake_controller import FakeController
from xarm_toolkit import ArmController


class TestArmController(unittest.TestCase):
    """Check the wrapper against a fake instead of a USB arm."""

    def setUp(self) -> None:
        self.driver = FakeController()
        self.arm = ArmController(self.driver)
        self.addCleanup(self.arm.close)

    def test_centre_click(self) -> None:
        self.arm.point_at(400.0, 300.0)
        self.assertEqual(self.driver.moves, [([(6, 500), (5, 500)], 500, False)])

    def test_edge_clicks(self) -> None:
        self.arm.point_at(0.0, 0.0)
        self.arm.point_at(800.0, 600.0, 750)
        self.assertEqual(self.driver.moves[0][0], [(6, 400), (5, 420)])
        self.assertEqual(self.driver.moves[1], ([(6, 600), (5, 580)], 750, False))

    def test_invalid_position_is_rejected_before_sending(self) -> None:
        with self.assertRaises(ValueError):
            self.arm.move_servos([(6, 500), (5, 1001)])
        self.assertEqual(self.driver.moves, [])

    def test_reads_and_unload_use_the_driver(self) -> None:
        self.arm.move_servo(6, 530)
        self.assertEqual(self.arm.read_servo_positions([6]), {6: 530})
        self.assertEqual(self.arm.get_battery_voltage(), 7.4)
        self.arm.unload_servos([6])
        self.assertEqual(self.driver.unloaded, [6])

    def test_close_twice(self) -> None:
        self.arm.close()
        self.arm.close()
        self.assertEqual(self.driver._device.close_count, 1)

    def test_missing_arm_explains_the_connection_error(self) -> None:
        with patch("xarm_toolkit.arm_controller.xarm.Controller", side_effect=OSError):
            with self.assertRaisesRegex(RuntimeError, "USB HID"):
                ArmController()
