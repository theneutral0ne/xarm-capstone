class FakeDevice:
    """Record calls that close the HID device."""

    def __init__(self) -> None:
        self.close_count = 0

    def close(self) -> None:
        self.close_count += 1


class FakeController:
    """Record the calls the toolkit would make to the xarm driver."""

    def __init__(self) -> None:
        self._device = FakeDevice()
        self.moves = []
        self.positions = {}
        self.unloaded = []

    def setPosition(self, servos, duration, wait) -> None:
        moves = [(servo.servo_id, servo.position) for servo in servos]
        self.moves.append((moves, duration, wait))
        self.positions.update(moves)

    def getPosition(self, servo_id) -> int:
        return self.positions[servo_id]

    def getBatteryVoltage(self) -> float:
        return 7.4

    def servoOff(self, servo_ids) -> None:
        self.unloaded.extend(servo_ids)
