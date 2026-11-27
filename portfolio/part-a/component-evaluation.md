# Part A component evaluation

Riley Allan  
28 November 2026

The Hiwonder xArm is suitable because it already has joints that can pan and tilt. Its controller board handles the servo bus and appears as a USB HID device. This means Python can use the existing driver instead of building a device protocol. The [Week 13 notes](Part%20A%20-%20xArm%20notes.md) have the source checks and the lab observations still to collect.

| Dependency | Version checked | Licence | Maintenance and reason for using it | Alternative or replacement |
|---|---|---|---|---|
| `xarm` | 0.0.4 | MIT, checked against the wheel's `LICENSE` | This release dates from 2021. It is a small driver with the position and battery functions needed for the arm. Pinning the checked version keeps the API predictable. [Distribution](https://pypi.org/project/xarm/0.0.4/) | A direct HID driver would mean implementing and testing the same protocol. |
| `hidapi` | 0.15.0 | BSD-style option from the installed wheel's licence choices | A 2025 release was available. It provides the Python USB HID calls that `xarm` uses. [Upstream licence options](https://github.com/trezor/cython-hidapi#license) | A different USB API would need changes in the driver. |
| `pygame` | 2.6.1 | LGPL 2.1 | A 2024 release was used. It handles a window and mouse events in one library. It is an optional extra for the click source. [Licence](https://www.pygame.org/docs/LGPL.txt) | Tkinter has a different event loop and would need the click source rewritten. |
| `pytest` | 9.2.0 | MIT | A 2026 release was used. It runs the Python tests, including the existing `unittest` style. It is a development extra. [Licence](https://github.com/pytest-dev/pytest/blob/main/LICENSE) | `unittest` alone could run the checks with a different command. |
| `setuptools` | 84.2.1 | MIT | Build tool used for the editable package. It supports `pyproject.toml` and the later ROS console entry points. [Licence](https://github.com/pypa/setuptools/blob/main/LICENSE) | Another Python build backend would need separate ROS packaging checks. |
| `rclpy` | 7.1.12 on Jazzy | Apache-2.0 | Jazzy package used to create the publisher, subscriber and integration test nodes. [Licence](https://github.com/ros2/rclpy/blob/jazzy/LICENSE) | A different client library would require rewriting the two ROS nodes. |
| `geometry_msgs` | 5.3.8 on Jazzy | Apache-2.0 | Jazzy package with the standard Point message. [Package manifest](https://github.com/ros2/common_interfaces/blob/jazzy/geometry_msgs/package.xml) | A custom message would need its own ROS interface package. |
| `colcon-core` | 0.21.3 | Apache-2.0 | ROS workspace build tool used with the common extensions for package discovery. [Licence](https://github.com/colcon/colcon-core/blob/master/LICENSE) | A manual install would need to recreate the same ROS package registration. |

The selected MIT and BSD-style terms allow coursework and commercial use, with notices kept when redistributing the licensed code. Pygame can be used in both settings under its LGPL terms. This project installs Pygame separately. If the library itself is distributed, its licence and the associated LGPL obligations apply. The project licence covers our code and each dependency retains its own terms.

A simple pan and tilt calculation is enough for this exercise. Keeping it in one method leaves a place to replace that calculation later without adding inverse kinematics now.
