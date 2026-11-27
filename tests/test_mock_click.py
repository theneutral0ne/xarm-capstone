import os
import unittest

import pygame

from xarm_toolkit.targets import TargetSelectionCancelled
from xarm_toolkit.targets.mock_click import MockClickTarget


class TestMockClickTarget(unittest.TestCase):
    """Check the click window without a screen or mouse."""

    def setUp(self) -> None:
        self.video_driver = os.environ.get("SDL_VIDEODRIVER")
        self.audio_driver = os.environ.get("SDL_AUDIODRIVER")
        os.environ["SDL_VIDEODRIVER"] = "dummy"
        os.environ["SDL_AUDIODRIVER"] = "dummy"
        pygame.init()
        self.addCleanup(self.restore_drivers)

    def restore_drivers(self) -> None:
        pygame.quit()
        for name, value in (("SDL_VIDEODRIVER", self.video_driver), ("SDL_AUDIODRIVER", self.audio_driver)):
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value

    def test_click_returns_a_float_pair(self) -> None:
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(400, 300)))
        result = MockClickTarget().get_target()
        self.assertEqual(result, (400.0, 300.0))
        self.assertTrue(all(isinstance(value, float) for value in result))

    def test_close_window_cancels(self) -> None:
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        with self.assertRaises(TargetSelectionCancelled):
            MockClickTarget().get_target()

    def test_escape_cancels(self) -> None:
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))
        with self.assertRaises(TargetSelectionCancelled):
            MockClickTarget().get_target()

    def test_custom_window_keeps_the_shared_coordinates(self) -> None:
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(200, 150)))
        with self.assertLogs("xarm_toolkit.targets.mock_click", level="WARNING"):
            result = MockClickTarget(window_size=(400, 300)).get_target()
        self.assertEqual(result, (400.0, 300.0))

    def test_persistent_window_keeps_queued_clicks_and_closes_on_escape(self) -> None:
        source = MockClickTarget(persistent=True)
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(80, 100)))
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(600, 450)))
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))

        self.assertEqual(source.get_target(), (80.0, 100.0))
        self.assertTrue(pygame.display.get_init())
        self.assertEqual(source.get_target(), (600.0, 450.0))
        with self.assertRaises(TargetSelectionCancelled):
            source.get_target()
        self.assertFalse(pygame.display.get_init())
