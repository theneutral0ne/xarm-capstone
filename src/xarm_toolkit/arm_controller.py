import os

import xarm


class ArmController:
    """Wrap the xArm controller and point it at screen coordinates."""

    PAN_ID = 6
    TILT_ID = 5
    CENTRE_POSITION = 500
    PAN_SPAN = 100
    TILT_SPAN = 80
    # Reference directions until checked on the lab arm.
    PAN_SIGN = 1
    TILT_SIGN = 1

    def __init__(self, controller: xarm.Controller | None = None) -> None:
        """Open the xArm or use a controller supplied for testing.

        Args:
            controller: An existing xarm controller or compatible fake.

        Raises:
            RuntimeError: The selected driver is missing or the USB arm cannot be opened.
        """
        self._servo_type = xarm.Servo
        if controller is None:
            if os.environ.get("XARM_SIM") == "1":
                try:
                    import xarm_sim
                except ImportError as error:
                    raise RuntimeError("Install the teacher's xarm_sim package to use XARM_SIM=1.") from error

                controller = xarm_sim.Controller("SIM", action_name=os.environ.get("XARM_SIM_ACTION"))
                self._servo_type = xarm_sim.Servo
            else:
                try:
                    controller = xarm.Controller("USB")
                except OSError as error:
                    raise RuntimeError("Could not open the xArm USB HID device.") from error

        self._controller = controller
        self._closed = False

    def move_servo(self, servo_id: int, position: int, duration_ms: int = 500) -> None:
        """Send a move to one servo.

        Args:
            servo_id: The servo to move.
            position: An integer servo position from 0 to 1000.
            duration_ms: Movement time in milliseconds.

        Raises:
            ValueError: The position or duration is out of range.
        """
        self.move_servos([(servo_id, position)], duration_ms)

    def move_servos(self, moves: list[tuple[int, int]], duration_ms: int = 500) -> None:
        """Send servo moves together in one command.

        Args:
            moves: Pairs of servo IDs and integer positions.
            duration_ms: Movement time in milliseconds.

        Raises:
            ValueError: The moves are empty or a position or duration is out of range.
        """
        if not moves:
            raise ValueError("At least one servo move is required.")
        if not isinstance(duration_ms, int) or not 0 <= duration_ms <= 65535:
            raise ValueError("Duration must be a whole number from 0 to 65535 ms.")

        servos = []
        for servo_id, position in moves:
            if not isinstance(position, int) or not 0 <= position <= 1000:
                raise ValueError("Servo position must be a whole number from 0 to 1000.")
            servos.append(self._servo_type(servo_id, position))

        self._controller.setPosition(servos, duration=duration_ms, wait=False)

    def read_servo_positions(self, servo_ids: list[int]) -> dict[int, int]:
        """Read the current position of each requested servo.

        Args:
            servo_ids: IDs to read from the driver.

        Returns:
            A mapping from each ID to its integer position.
        """
        positions = {}
        for servo_id in servo_ids:
            positions[servo_id] = self._controller.getPosition(servo_id)

        return positions

    def get_battery_voltage(self) -> float:
        """Read the arm's battery voltage in volts.

        Returns:
            The driver's measured voltage.

        Raises:
            RuntimeError: The arm does not reply with a voltage.
        """
        voltage = self._controller.getBatteryVoltage()
        if voltage is None:
            raise RuntimeError("The xArm did not return a battery voltage.")

        return voltage

    def unload_servos(self, servo_ids: list[int]) -> None:
        """Unload the requested servos through the driver.

        Args:
            servo_ids: IDs to unload.
        """
        self._controller.servoOff(servo_ids)

    def point_at(self, x: float, y: float, duration_ms: int = 500) -> None:
        """Point the pan and tilt servos at a target.

        Args:
            x: Target x in the shared 800 by 600 pixel space.
            y: Target y in the shared 800 by 600 pixel space.
            duration_ms: Movement time in milliseconds.

        Raises:
            ValueError: The target is outside the shared space or duration is invalid.
        """
        pan, tilt = self._calculate_angles(x, y)
        self.move_servos([(self.PAN_ID, pan), (self.TILT_ID, tilt)], duration_ms)

    def _calculate_angles(self, x: float, y: float) -> tuple[int, int]:
        """Scale shared pixel coordinates into pan and tilt servo positions."""
        if not 0 <= x <= 800 or not 0 <= y <= 600:
            raise ValueError("Target must be inside the 800 by 600 space.")

        horizontal = (x - 400) / 400
        vertical = (y - 300) / 300
        pan = self.CENTRE_POSITION + horizontal * self.PAN_SPAN * self.PAN_SIGN
        tilt = self.CENTRE_POSITION + vertical * self.TILT_SPAN * self.TILT_SIGN
        return round(pan), round(tilt)

    def close(self) -> None:
        """Release the USB device if one was opened."""
        if not self._closed:
            # xarm 0.0.4 has no public close method.
            device = self._controller._device
            if device is not None:
                device.close()
            self._closed = True

    def __enter__(self) -> "ArmController":
        """Return this wrapper for use in a with block."""
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        """Close the controller on leaving a with block."""
        self.close()
