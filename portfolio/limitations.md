# Limitations

| Limitation | When it matters | Next check |
| --- | --- | --- |
| The coordinates use a linear approximation. The simulator joint readings followed the five test clicks. Physical accuracy still needs checking. | The arm can point too far or move the opposite way if the mounting or direction differs. | Observe centre and edge clicks on the lab arm. Adjust the signs and spans, then record the pointing error at the same positions. |
| The move is open loop. The driver can read the positions but pointing does not use the readings. | A blocked or underpowered servo can stop short even though the command was sent. | Read back the positions after the movement time, compare them to the requested positions and report a fault if they differ beyond an agreed tolerance. |
| The interface holds one target at a time. The stub has no real tracking policy. | Two people in view could make a live source switch targets if selection is left up to message order. | Confirm how ARI reports identities and choose how long to keep a track before switching. |
| An HID move is sent without waiting for a reply. | A disconnect or dropped report can leave the arm at the last position. An error can reach the process on a failed write, but an accepted write does not prove that the arm moved. | Test rollback to a safe idle state with the instructor, report disconnects and verify positions before continuing after reconnecting. |
