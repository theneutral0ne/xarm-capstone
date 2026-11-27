from .target_source import TargetSelectionCancelled, TargetSource


class ARIPersonTracker(TargetSource):
    """Represent the planned ARI target source for the next session."""

    def get_target(self) -> tuple[float, float]:
        """Signal that the stub has no target.

        Raises:
            TargetSelectionCancelled: The Week 14 stub has no target data.
        """
        raise TargetSelectionCancelled("No ARI target has been received.")
