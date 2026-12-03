# Part D ROS 2

I kept the ROS nodes separate from the arm code. The publisher sends a `geometry_msgs/Point` from Pygame on `/target_xy`. The subscriber sends x and y to `point_at()`. It opens the controller once and closes it when the node stops. The default move takes 500 ms. [Sequence diagram](architecture.md#arm-and-transport)

## Run the simulator

Build the [teacher simulator](https://github.com/prgrobots/hiwonder_xArm_1s/tree/0ad2a417504a6852d06e978c28e6689b710e56fc). Install its Python package in the capstone virtual environment.

```bash
python -m pip install ~/hiwonder_xArm_1s/xarm_sim
```

Open another terminal and start the simulator.

```bash
source /opt/ros/jazzy/setup.bash
source ~/hiwonder_xArm_1s/install/setup.bash
ros2 launch learm_ros2 sim.launch.py
```

Run `XARM_SIM=1 ros2 run xarm_ros2_node xarm_node` in terminal 1. Use the same commands for terminals 2 and 3. [Running the ROS nodes](../README.md#running).

## Tests and demo

I tested the full path with a fake controller. The click at (600, 150) came through ROS and sent pan 550 and tilt 460 to the controller. The package built and all 21 tests passed on Windows with Jazzy. [Clean checkout build and tests](evidence/week17-fresh-install.txt)

If Pygame hangs on Windows, set `$env:SDL_DIRECTINPUT_ENABLED = '0'` in PowerShell before running the tests.

The 25-second video shows the build, both nodes in the ROS terminal, Pygame clicks and the arm moving in the simulator. [Video](evidence/week16-sim-demo.mp4) and [ROS terminal and joint feedback](evidence/week16-simulator.txt).

The Week 16 exercise allows the simulator. The final checklist asks for the physical arm. I still need to check USB, pointing accuracy and any changes when moving to the shared setup. [Session 16](https://civ-rob.netlify.app/sessions/session-16/) and [AT3 checklist](https://civ-rob.netlify.app/assessments/#at3-xarm-integration-capstone-sessions-1317).
