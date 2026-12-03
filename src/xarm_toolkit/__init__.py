"""Point a Hiwonder xArm at screen coordinates."""

from .arm_controller import ArmController
from .targets import MockClickTarget, TargetSelectionCancelled, TargetSource

__all__ = ["ArmController", "TargetSource", "TargetSelectionCancelled", "MockClickTarget"]
