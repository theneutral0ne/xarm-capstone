# Part C ARI and the swap test

## ARI investigation

NM TAFE published a topic list from a live run of Isabella. It includes a body tracking topic with an example body ID. The class recording would confirm which topic was used in Week 15.

| Check | What I found |
| --- | --- |
| Topic | `/humans/bodies/usdhl/skeleton2d` in the live list. The body ID depends on the tracked body. |
| Type and fields | `hri_msgs/Skeleton2D` has a `header` and a `skeleton` array. Each keypoint has `x`, `y` and a confidence value `c`. |
| Frame and units | The points use normalised image coordinates. The message has `header.frame_id`. A class sample and a short movement test would confirm the frame ID and axis directions. |
| Rate and loss of tracking | The class publish rate and what the topic sends when someone leaves the frame are still unknown. |
| Connection | NM TAFE documents ROS 1 on Isabella and a WebSocket rosbridge. I'd check with the lab instructor how to pass the topic to ROS 2 Jazzy. |

[NM TAFE live topic list](https://github.com/NM-TAFE/Isabella_Robot_Doc/blob/main/docs/software/ROS-Nodes-and-Services.md#hri--human-perception), [message definition](https://github.com/NM-TAFE/Isabella_Robot_Doc/blob/main/ros_nodes/hri_fullbody_node.md), [ROS 1 notes](https://github.com/NM-TAFE/Isabella_Robot_Doc/blob/main/docs/software/tf.md) and [PAL ARI documentation](https://docs.pal-robotics.com/ari/sdk/23.1.11/social-perception/detect-face.html).

## Data contract

The mock already returns x and y in an 800 by 600 pixel space. ARI sends a list of normalised keypoints. I'd start with the neck point and check its confidence, then scale its x and y into the pixel space. That assumes the axes match Pygame. I'd check by moving right and down in the camera view. Any conversion goes in `_to_target` so the arm code stays the same.

The stub clears the last point when a mock message has no target. Then `get_target()` raises `TargetSelectionCancelled`. The class samples would show when a live source should clear the point.

## Swap test

The mock and the ARI stub both sent the centre point through `run(source)` in the test. The fake arm got the same positions each time. With no target, the ARI stub stopped before opening the arm. [Test and ARI command output](evidence/week17-fresh-install.txt).

```bash
XARM_SIM=1 python scripts/swap_demo.py mock
python scripts/swap_demo.py ari
```

[Mock swap demo in the simulator](evidence/week15-sim-demo.mp4).

[Session 15](https://civ-rob.netlify.app/sessions/session-15/)
