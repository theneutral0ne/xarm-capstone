import argparse

from xarm_toolkit.arm_controller import ArmController
from xarm_toolkit.targets import TargetSelectionCancelled, TargetSource
from xarm_toolkit.targets.ari_tracker import ARIPersonTracker
from xarm_toolkit.targets.mock_click import MockClickTarget


def run(source: TargetSource) -> None:
    """Aim at each target until the source cancels.

    Args:
        source: The source to take targets from.
    """
    try:
        x, y = source.get_target()
        with ArmController() as arm:
            while True:
                arm.point_at(x, y)
                x, y = source.get_target()
    except TargetSelectionCancelled as error:
        print(error)


def main() -> None:
    """Choose a target source and run the aiming loop."""
    parser = argparse.ArgumentParser()
    parser.add_argument("source", choices=["mock", "ari"])
    parser.add_argument("--topic", default="/UNRESOLVED_ari_person_topic")
    args = parser.parse_args()

    if args.source == "mock":
        source = MockClickTarget()
    else:
        source = ARIPersonTracker(topic=args.topic)

    run(source)


if __name__ == "__main__":
    main()
