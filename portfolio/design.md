# Design notes

The arm needs a pair of coordinates. Pygame reads clicks and the ARI stub will adapt tracking data to the same pair. The arm code stays separate from the control loop and input source.

`TargetSource.get_target()` returns two floats in an 800 by 600 pixel space. The top left is the origin, x increases to the right and y increases downwards. A source raises `TargetSelectionCancelled` when it stops.

```mermaid
classDiagram
    class TargetSource {
        <<abstract>>
        +get_target()
    }
    class TargetSelectionCancelled
    class MockClickTarget
    class ARIPersonTracker
    class ArmController {
        +point_at(x, y, duration_ms)
        +move_servo(servo_id, position, duration_ms)
        +move_servos(moves, duration_ms)
        +read_servo_positions(servo_ids)
        +get_battery_voltage()
        +unload_servos(servo_ids)
        +close()
    }
    class Driver["xarm.Controller"]
    MockClickTarget --|> TargetSource
    ARIPersonTracker --|> TargetSource
    TargetSource ..> TargetSelectionCancelled : raises on cancel
    ArmController o-- Driver : wraps
```

For Week 14, connect the Pygame source to the arm in a plain Python loop. Use an injected controller to test the arm and synthetic events to test Pygame. Week 15 will add the ARI adapter behind the same contract. Week 16 will wrap the library with ROS 2 nodes.

The reference arm uses pan ID 6 and tilt ID 5. Start the calculation at position 500 and use a limited span around it. Keep the spans and direction signs together so they can be tuned after calibration. Test results with the fake verify the numbers only.

[Session 13](https://civ-rob.netlify.app/sessions/session-13/) · [Session 14](https://civ-rob.netlify.app/sessions/session-14/)
