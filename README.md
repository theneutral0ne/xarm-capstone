# xArm Toolkit

The toolkit points a Hiwonder xArm at targets in a shared 800 by 600 pixel space. In Week 14, a plain Python script passes Pygame clicks to the arm.

```sh
python -m pip install -e ".[mock,dev]"
python -m pytest -v
```

The tests use a fake controller and synthetic Pygame events. After checking the lab arm and its mapping, run `python scripts/click_demo.py`. Press Escape or close the window to stop.

See the [class diagram and contract](portfolio/design.md) and [component evaluation](portfolio/part-a/component-evaluation.md).
