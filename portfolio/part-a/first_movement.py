import argparse

import xarm


def main() -> None:
    """Check the battery, move one confirmed servo and read it back."""
    parser = argparse.ArgumentParser(description="Run the first xArm movement check.")
    parser.add_argument("servo_id", type=int, choices=range(1, 7))
    args = parser.parse_args()

    controller = xarm.Controller("USB")
    try:
        print("Battery voltage:", controller.getBatteryVoltage())
        controller.setPosition(xarm.Servo(args.servo_id, 500), duration=750, wait=True)
        controller.setPosition(xarm.Servo(args.servo_id, 525), duration=750, wait=True)
        print("Servo position:", controller.getPosition(args.servo_id))
    finally:
        controller._device.close()


if __name__ == "__main__":
    main()
