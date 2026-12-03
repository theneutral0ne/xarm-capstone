# xArm architecture

## Overview

The Hiwonder xArm provides the movement. The instructor's ARI provides tracking for the planned live source. The work in this project is the part between them. It takes a target coordinate and passes it to an arm controller that already knows how to move the servos. Pygame supplies the working target source. ARI is represented by a stub until the shared robot's topic and message format have been checked. The recorded ROS 2 simulator demo uses Pygame as its target source.

```mermaid
flowchart LR
    subgraph Real["1. Real system and mock input"]
        ARI["PAL Robotics ARI"]
        UI["Pygame window"]
    end
    subgraph Tracking["2. Tracking data"]
        Message["ARI tracking topic and fields to confirm"]
    end
    subgraph Integration["3. Integration layer"]
        Mock["MockClickTarget"]
        Stub["ARIPersonTracker stub"]
        ROS["ROS 2 Point publisher and subscriber"]
        Arm["ArmController and xarm driver"]
        Mock --> ROS --> Arm
        Stub -. mocked swap test .-> Arm
    end
    subgraph Hardware["4. Hardware"]
        HID["Hiwonder xArm over USB HID"]
    end
    ARI -. pending lab check .-> Message
    Message -. planned adapter .-> Stub
    UI --> Mock
    Arm --> HID
```

The toolkit can also run without the ROS nodes. The Python swap demo passes each pair directly from the source to the controller. Both paths use the same pointing code.

## The shared interface

Both sources implement `get_target()`. It returns a pair of floats in an 800 by 600 coordinate space. The origin is in the top left. X increases to the right and Y increases down the screen. The source raises `TargetSelectionCancelled` when it can no longer supply a target. That gives the loop one way to stop, including when someone closes the Pygame window or the stub has no target. A source using a different resolution has to convert its own coordinates before returning them.

The [swap test](part-c.md) used both source classes in the same `run(source)` function. Each returned the centre point and the fake controller recorded the same pair of positions. The test also checked that the controller was closed. The standalone ARI command exited through the same cancel exception before opening a controller. The arm code stayed the same across the swap.

[Toolkit class diagram](design.md).

## Source mocking

Pygame behaves like a simple source of targets. It gives the operator control over exact positions, so centre and edge cases are easy to repeat. It does not simulate a detector, a camera frame or a person. The tests can post mouse and keyboard events and still call the real source methods. The default window is 800 by 600. If its size is changed, the source scales back to the shared space.

The ARI test sends a small fake message with `x` and `y` already in that space. Those names and units belong to the fake message. Once the real fields, reference frame and scale are recorded, the translation belongs in `_to_target`. The lock keeps the latest pair together while messages and reads happen on different threads. A mock frame with no target clears the latest stored point. The real robot's behaviour when it loses a track remains to be checked.

## Arm and transport

The [Part A notes](part-a/Part%20A%20-%20xArm%20notes.md) record the inspected USB driver calls. The [component evaluation](part-a/component-evaluation.md) explains the hardware and library choices. The toolkit uses the `xarm` driver's USB controller and sends both servo positions in one move request. The reference arm maps ID 6 to pan and ID 5 to tilt. The centre is 500. Clicks further from the centre change pan or tilt in proportion to the offset. The movement spans and signs are provisional until the lab arm is calibrated.

The teacher simulator uses the same calls for sending moves and reading positions. The `XARM_SIM` switch selects that driver. The screen mapping and ROS nodes stay the same. In the simulated run, feedback came from `/joint_states` and the reported positions matched the requested pan and tilt.

The ROS publisher creates a `Point` with `z` set to zero. The subscriber reads `x` and `y` and forwards them with its configured duration. These nodes handle transport and lifecycle. The source handles the window and the controller handles the maths. This keeps one mapping to maintain whether the point comes through ROS or directly from a script. The topic fits because a click sends a position and does not need a reply. ROS tools can subscribe to the same topic to verify the coordinate. The shared topic and movement duration are parameters so the nodes can be set up for the lab without edits. The controller opens once per subscriber and closes when the node shuts down.

```mermaid
sequenceDiagram
    actor User
    participant Source as MockClickTarget
    participant Pub as click_publisher
    participant Topic as /target_xy
    participant Sub as xarm_node
    participant Arm as ArmController
    participant Driver as xarm USB driver
    User->>Source: Click a position
    Source-->>Pub: x and y
    Pub->>Topic: Point(x, y, 0.0)
    Topic->>Sub: Deliver Point
    Sub->>Arm: point_at(x, y, duration_ms)
    Arm->>Driver: Send pan and tilt positions
```

## Tests and evidence

A fake can be passed to `ArmController`, so its public methods run unchanged in the tests. The fake records the positions and duration, reports positions and battery voltage, and records closure. The Pygame tests cover coordinate scaling and cancellation. The mocked ARI message tests cover a target update and loss of the target. These tests require no lab hardware and can run in a CI environment with the Pygame dummy drivers.

The Jazzy integration test posted a Pygame click at (600, 150). The subscriber received the point through ROS and requested positions of 550 and 460 from the fake controller. A separate terminal check listed both nodes and echoed the point. The [build and test output](part-d.md) show that the software sends the expected command. The [simulator joint feedback check](evidence/week16-simulator.txt) records the five points. Physical alignment and USB behaviour still need a lab check.

[Session 17 architecture brief](https://civ-rob.netlify.app/sessions/session-17/)
