# Part C ARI and the swap test

## ARI investigation

The topic needs to be checked on the instructor's ARI. The unresolved topic name in the stub is a placeholder.

| What to check | Finding | Evidence to capture |
| --- | --- | --- |
| ROS version and connection | Pending lab access | ROS version, how the workstation connects, and whether a bridge is needed |
| Topic name | Pending lab access | Topic list and the tracking topic selected |
| Message type and fields | Pending lab access | Topic info, message definition and a few messages |
| Position, origin and axes | Pending lab access | Compare the fields while moving left, right, up and down |
| Range and update rate | Pending lab access | Values while walking across the view and topic rate |
| Person, face or object tracking | Pending lab access | What the topic tracks and what it sends when tracking is lost |

Use the matching ROS 1 or ROS 2 commands in Session 15 to list, inspect, echo and measure the topic.

## Data contract

The arm takes two floats in an 800 by 600 space. The origin is at the top left. The mock messages supply x and y in that space. The actual field names, units and axes depend on the lab findings. Any scaling or axis change belongs inside _to_target.

Extra fields only matter if they affect which target to use or whether the target is valid. For example, a real message may include confidence or a track ID. A mock frame with no target clears the last position. get_target then raises TargetSelectionCancelled.

## Swap test

The same run function took coordinates from both sources in the test and sent the same centre position to the fake arm. Both test runs closed the controller. The ARI command also exited cleanly with no message. ArmController is the same as Week 14.

- [Pytest output](evidence/week15-tests.txt)
- [ARI stub command output](evidence/week15-ari-abort.txt)

The Pygame-to-arm recording needs the lab arm. The real topic and data-contract comparison also need the shared ARI.

[Session 15](https://civ-rob.netlify.app/sessions/session-15/) and [ARI topic notes](https://civ-rob.netlify.app/capstone-xarm/researching-ari-topics/)
