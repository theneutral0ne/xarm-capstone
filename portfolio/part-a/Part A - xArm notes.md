# Week 13 xArm notes

Riley Allan  
28 November 2026

## Components

The xArm moves the joints. Its controller board sends commands to the servos and shows up on the computer as USB HID. The Python `xarm` package talks to the board through `hidapi`. Our code will give it a target and turn that into servo positions.

## Driver notes

I read the `xarm` 0.0.4 package installed in a local Python 3.12 environment. The USB connection uses `Controller("USB")`. The table lists its public methods in that version.

| Method | What it does |
|---|---|
| `setPosition(servos, position=None, duration=1000, wait=False)` | Sends one or more servo positions. For a single ID, pass its position separately. A `Servo` or list of `Servo` objects carries its own position. Duration is in milliseconds. `wait=True` waits for that amount of time. |
| `getPosition(servos, degrees=False)` | Reads one ID or `Servo` and returns its position. A list of `Servo` objects is updated in place. `degrees=True` changes a single result to degrees. |
| `getBatteryVoltage()` | Reads the board voltage in volts. The driver returns `None` if it gets no reply. |
| `servoOff(servos=None)` | Unloads the servo IDs supplied. With no argument it unloads all six. |
| `usb_event_handler(data, event_type)` | Receives an internal USB event and copies its data into the driver input buffer. We do not call it from the app. |

`Servo` holds an ID and a position. It accepts integers from 0 to 1000 or a float angle from -125 to 125 degrees. `xarm.util.Util` converts between those two scales. The driver has no public close method, so the wrapper will isolate the HID handle close in one method.

The reference follower opens the USB controller and builds one `Servo` per joint. It reads joint angles in radians, divides by 1.570, multiplies by 500, adds 500 and converts to an integer. Then it sends the list with `setPosition`.

| Reference servo ID | Joint |
|---|---|
| 6 | Shoulder pan |
| 5 | Shoulder lift |
| 4 | Elbow |
| 3 | Wrist flex |
| 2 | Wrist roll |
| 1 | Right gripper |

These are the reference IDs. The actual joint mapping, movement direction and clearance still need checking on the lab arm.

## Decisions for Week 14

- Raise an error for servo positions outside 0 to 1000. That makes a bad command clear.
- Raise a clear connection error if the HID device is unavailable.
- Use position read-back in the first-movement check. Normal pointing can send a move without blocking on read-back.

## Setup and evidence

The course environment is Ubuntu 24.04 with ROS 2 Jazzy, under WSL2 or in a VM. For a physical arm, record the actual `lsusb` entry, the available `/dev/hidraw*` device and the udev rule used. With WSL2, confirm USB passthrough before trying the script.

The local check was source reading and Python package installation on Windows. WSL2 is unavailable here and the local device check did not find the course reference HID ID. Linux HID evidence, battery voltage, movement and position read-back are still lab checks. Run `python first_movement.py <confirmed-servo-id>` after confirming the ID and available movement on the lab arm, then record what it prints.

## Sources

- [Session 13](https://civ-rob.netlify.app/sessions/session-13/)
- [xarm 0.0.4 distribution](https://pypi.org/project/xarm/0.0.4/)
- [Course follower reference](https://github.com/KaburaJ/hiwonder_xArm_1s/blob/main/learm_ros2/learm_ros2/follower.py)
