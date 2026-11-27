import unittest

from xarm_toolkit.targets import TargetSelectionCancelled, TargetSource
from xarm_toolkit.targets.ari_tracker import ARIPersonTracker
from xarm_toolkit.targets.mock_click import MockClickTarget


class TestTargetSource(unittest.TestCase):
    """Check that each source uses the same interface and cancel exception."""

    def test_sources_implement_target_source(self) -> None:
        self.assertTrue(issubclass(MockClickTarget, TargetSource))
        self.assertTrue(issubclass(ARIPersonTracker, TargetSource))

    def test_empty_ari_stub_uses_the_cancel_exception(self) -> None:
        with self.assertRaises(TargetSelectionCancelled):
            ARIPersonTracker().get_target()

    def test_cancel_is_a_runtime_error(self) -> None:
        self.assertTrue(issubclass(TargetSelectionCancelled, RuntimeError))
