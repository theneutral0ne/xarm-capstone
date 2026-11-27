# Part D ROS 2 integration

The click publisher gets an x and y from MockClickTarget and sends a geometry_msgs Point. The arm node listens on the same topic and calls point_at. The publisher owns the window. The arm node owns the USB controller and closes it at shutdown. Both default to target_xy. The arm movement time defaults to 500 ms.

The toolkit is separate so the same point_at call works in the Python demo, ROS node and tests. Putting the servo mapping in the subscriber would give the demo and node different ways to point the arm. Keeping Pygame code out of the publisher also lets the click source own the window and coordinate scaling.

## Verified on Windows with ROS 2 Jazzy

- [Colcon build output](evidence/week16-colcon.txt)
- [Pytest output](evidence/week16-tests.txt)
- [Screenshot of the ROS node list and topic echo](evidence/week16-ros-graph.png)
- [ROS terminal output](evidence/week16-ros-graph.txt)

The 21 tests passed with a fake arm and Pygame events. In the ROS check, the click at (600, 150) became Point(600.0, 150.0, 0.0). The subscriber sent pan 550 and tilt 460 to the fake controller. The CLI commands discovered both nodes and echoed that same point. This verifies the software path. It leaves physical movement and pointing accuracy to the lab check.

## Lab demonstration

Build and source the workspace with Jazzy. Run the two commands in separate terminals.

```bash
ros2 run xarm_ros2_node xarm_node
ros2 run xarm_ros2_node click_publisher
```

Use a third terminal for the ROS checks.

```bash
ros2 node list
ros2 topic echo /target_xy
```

Record 20 to 30 seconds with the Pygame window, terminal and physical arm visible. Click left, right, higher and lower while the echoed points are visible. Capture what the arm actually does. The lab and shared installation tests are pending. Record any bench-to-installation differences if the class gets access to both setups.

[Session 16](https://civ-rob.netlify.app/sessions/session-16/)
