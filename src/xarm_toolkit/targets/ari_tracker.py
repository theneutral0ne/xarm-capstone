import logging
import threading
from types import SimpleNamespace

from .target_source import TargetSelectionCancelled, TargetSource


class ARIPersonTracker(TargetSource):
    """Provide the latest tracked target through the shared interface."""

    def __init__(self, topic: str = "/UNRESOLVED_ari_person_topic") -> None:
        """Set up the stub and its empty target.

        Args:
            topic: The tracking topic to use once it is verified.
        """
        self.topic = topic
        self._latest_target: tuple[float, float] | None = None
        self._lock = threading.Lock()
        logging.getLogger(__name__).warning("ARI tracker is a stub for %s. No live subscription.", topic)

    def _to_target(self, msg: SimpleNamespace | None) -> tuple[float, float] | None:
        """Translate a mock message in the shared pixel space.

        Mock fields x and y are already screen coordinates. ARI's real fields,
        reference frame and scale still need to be checked in the lab.
        """
        if msg is None:
            return None

        x = float(msg.x)
        y = float(msg.y)
        if 0 <= x < 800 and 0 <= y < 600:
            return x, y

        return None

    def _on_msg(self, msg: SimpleNamespace | None) -> None:
        """Store the target from the latest message."""
        with self._lock:
            self._latest_target = self._to_target(msg)

    def get_target(self) -> tuple[float, float]:
        """Return the latest tracked target.

        Returns:
            The target's x and y in the shared pixel space.

        Raises:
            TargetSelectionCancelled: No target is available.
        """
        with self._lock:
            if self._latest_target is None:
                raise TargetSelectionCancelled("No ARI target has been received.")

            return self._latest_target
