from xarm_toolkit import ArmController
from xarm_toolkit.targets import TargetSelectionCancelled
from xarm_toolkit.targets.mock_click import MockClickTarget


def main() -> None:
    """Pass each Pygame click to the arm until the window closes."""
    source = MockClickTarget()
    with ArmController() as arm:
        try:
            while True:
                x, y = source.get_target()
                arm.point_at(x, y)
        except TargetSelectionCancelled:
            pass


if __name__ == "__main__":
    main()
