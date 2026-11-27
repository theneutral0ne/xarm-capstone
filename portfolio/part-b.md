# Part B toolkit evidence

The [design notes](design.md) have the UML and the shared coordinate space. The design commit comes before the implementation. The 800 by 600 float pair is enough for the arm to aim. It also gives Pygame and the later ARI adapter one format to agree on. Both end through the same cancel exception.

All 13 tests passed. The controller fake records positions and durations. The click tests post Pygame events in a headless window. The physical click-to-arm demonstration and calibration still need the lab arm.

- [Screenshot of pytest output](evidence/week14-tests.png)
- [Test output](evidence/week14-tests.txt)

[Session 14](https://civ-rob.netlify.app/sessions/session-14/)
