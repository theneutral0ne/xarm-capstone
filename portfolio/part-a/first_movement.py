import argparse
import os

import xarm


def main() -> None:
    """Check the battery, move one confirmed servo and read it back."""
    parser = argparse.ArgumentParser(description="Run the first xArm movement check.")
    parser.add_argument("servo_id", type=int, choices=range(1, 7))
    args = parser.parse_args()

    simulated = os.environ.get("XARM_SIM") == "1"
    if simulated:
        import xarm_sim as driver
        controller = driver.Controller("SIM", action_name=os.environ.get("XARM_SIM_ACTION"))
    else:
        driver = xarm
        controller = driver.Controller("USB")

    try:
        voltage_label = "Simulated battery voltage:" if simulated else "Battery voltage:"
        print(voltage_label, controller.getBatteryVoltage())
        controller.setPosition(driver.Servo(args.servo_id, 500), duration=750, wait=True)
        controller.setPosition(driver.Servo(args.servo_id, 525), duration=750, wait=True)
        print("Servo position:", controller.getPosition(args.servo_id))
    finally:
        if controller._device is not None:
            controller._device.close()


if __name__ == "__main__":
    main()
