import unittest
from types import SimpleNamespace
from unittest.mock import patch

from fake_controller import FakeController
from scripts.swap_demo import run
from xarm_toolkit.arm_controller import ArmController
from xarm_toolkit.targets import TargetSelectionCancelled
from xarm_toolkit.targets.ari_tracker import ARIPersonTracker
from xarm_toolkit.targets.mock_click import MockClickTarget


class TestSwapDemo(unittest.TestCase):
    def test_both_sources_use_the_same_arm_loop(self):
        ari = ARIPersonTracker()
        ari._on_msg(SimpleNamespace(x=400, y=300))
        mock = MockClickTarget()

        for source, target in [(mock, (400.0, 300.0)), (ari, ari.get_target())]:
            with self.subTest(source=type(source).__name__):
                controller = FakeController()
                with patch("scripts.swap_demo.ArmController", return_value=ArmController(controller)):
                    with patch.object(source, "get_target", side_effect=[target, TargetSelectionCancelled()]):
                        run(source)

                self.assertEqual([([(6, 500), (5, 500)], 500, False)], controller.moves)
                self.assertEqual(1, controller._device.close_count)

    def test_empty_ari_can_cancel_without_an_arm(self):
        with patch("scripts.swap_demo.ArmController") as arm:
            run(ARIPersonTracker())

        arm.assert_not_called()
