# xarm_toolkit

I used Pygame to pick an x and y point. The publisher sends it on `/target_xy` and the subscriber uses it to move the xArm.

## Overview

Pygame and the ARI stub give the arm code the same kind of point. That lets me swap the target source without changing how the arm moves. [Class diagram](portfolio/design.md) and [sequence diagram](portfolio/architecture.md#arm-and-transport).

## Prerequisites

Use Ubuntu 24.04 in WSL2 or a VM with a desktop, Python 3.12 and ROS 2 Jazzy. [Jazzy setup](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html)

Use USB passthrough in a VM. For WSL2, share the device and run `usbipd attach --wsl --busid BUS_ID` in PowerShell. Check it in Ubuntu with `lsusb`. [WSL USB setup](https://learn.microsoft.com/en-us/windows/wsl/connect-usb#attach-a-usb-device) and [Session 13 udev rule](https://civ-rob.netlify.app/sessions/session-13/).

## Installation

Run this from the repo folder. The pip install includes `xarm`, `hidapi` and Pygame.

```bash
sudo apt install python3-venv libusb-1.0-0-dev libudev-dev ros-jazzy-geometry-msgs
source /opt/ros/jazzy/setup.bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install -e ".[mock,dev]" colcon-common-extensions
python -m pip install --ignore-installed --no-deps colcon-core
cd ros2_ws
colcon build --packages-select xarm_ros2_node
source install/setup.bash
cd ..
```

## Running

Open three terminals in the repo folder. Run these commands in each one.

```bash
source /opt/ros/jazzy/setup.bash
source .venv/bin/activate
source ros2_ws/install/setup.bash
```

Terminal 1 runs the arm. Terminal 2 opens Pygame. Terminal 3 checks what comes through ROS.

```bash
# Terminal 1
ros2 run xarm_ros2_node xarm_node

# Terminal 2
ros2 run xarm_ros2_node click_publisher

# Terminal 3
ros2 node list
ros2 topic echo /target_xy
```

Click a target in Pygame. Press Escape to close the window and Ctrl+C to stop the arm node.

For the simulator, follow the [Part D setup](portfolio/part-d.md#run-the-simulator).

## Testing

Run `python -m pytest -v` from the repo folder after sourcing the workspace. The tests use a fake controller and simulated clicks, so you can run them without the arm. [Test results](portfolio/evidence/week17-fresh-install.txt)

## Demo

The [25-second video](portfolio/evidence/week16-sim-demo.mp4) is from the simulator. It shows the build, ROS terminal, Pygame clicks and arm movement. The rest of the evidence is in the [portfolio](portfolio/README.md).

## Licence

[MIT](LICENSE). The dependency licences are in [Part A](portfolio/part-a/component-evaluation.md).
