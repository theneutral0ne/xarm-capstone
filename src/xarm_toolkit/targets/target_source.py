from abc import ABC, abstractmethod


class TargetSelectionCancelled(RuntimeError):
    """Signal that the source has stopped providing targets."""


class TargetSource(ABC):
    """Supply targets in the shared 800 by 600 pixel space."""

    @abstractmethod
    def get_target(self) -> tuple[float, float]:
        """Return the next target as two floats.

        The origin is top left, x grows rightwards and y grows downwards.

        Returns:
            The target's x and y in the shared pixel space.

        Raises:
            TargetSelectionCancelled: The source stops or has no remaining target.
        """
