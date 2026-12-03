# Part B xArm toolkit

I used the same target format for Pygame and the ARI stub. The window uses 800 by 600 pixels, with x going right and y going down. The controller takes the point and works out the pan and tilt. [Design notes and class diagram](design.md)

I tested the controller without hardware and ran the standalone click demo in the teacher simulator. The left and right clicks moved the base and the high and low clicks changed the tilt. [Pytest screenshot](evidence/week14-tests.png), [click demo](evidence/week14-sim-demo.mp4) and [standalone script](../scripts/click_demo.py).
