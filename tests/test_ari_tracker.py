import unittest
from types import SimpleNamespace

from xarm_toolkit.targets import TargetSelectionCancelled
from xarm_toolkit.targets.ari_tracker import ARIPersonTracker


class TestARIPersonTracker(unittest.TestCase):
    def setUp(self):
        self.source = ARIPersonTracker(topic="/test/person")

    def test_get_target_cancels_before_any_message(self):
        with self.assertRaises(TargetSelectionCancelled):
            self.source.get_target()

    def test_latest_mock_message_supplies_float_coordinates(self):
        self.source._on_msg(SimpleNamespace(x=100, y=200))
        self.source._on_msg(SimpleNamespace(x=400, y=300))

        x, y = self.source.get_target()

        self.assertEqual((400.0, 300.0), (x, y))
        self.assertIsInstance(x, float)
        self.assertIsInstance(y, float)

    def test_frame_without_target_clears_previous_target(self):
        self.source._on_msg(SimpleNamespace(x=400, y=300))
        self.source._on_msg(None)

        with self.assertRaises(TargetSelectionCancelled):
            self.source.get_target()

    def test_out_of_bounds_target_cancels(self):
        self.source._on_msg(SimpleNamespace(x=800, y=200))

        with self.assertRaises(TargetSelectionCancelled):
            self.source.get_target()
