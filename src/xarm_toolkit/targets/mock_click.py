import logging

from .target_source import TargetSelectionCancelled, TargetSource

logger = logging.getLogger(__name__)


class MockClickTarget(TargetSource):
    """Read mouse clicks and return coordinates in the shared pixel space."""

    def __init__(self, title: str = "xArm target", window_size: tuple[int, int] = (800, 600), persistent: bool = False) -> None:
        """Set up the click window.

        Args:
            title: Text in the window title bar.
            window_size: Window width and height in pixels.
            persistent: Keep the window open between calls to get_target.

        Raises:
            ValueError: Either window dimension is zero or negative.
        """
        if window_size[0] <= 0 or window_size[1] <= 0:
            raise ValueError("Window dimensions must be positive.")

        self._title = title
        self._size = window_size
        self._persistent = persistent
        self._window = None
        if window_size != (800, 600):
            logger.warning("Click coordinates will be scaled to 800 by 600.")

    def get_target(self) -> tuple[float, float]:
        """Open the window if needed and wait for a click.

        Returns:
            The clicked x and y in the shared pixel space.

        Raises:
            TargetSelectionCancelled: The user closes the window or presses Escape.
        """
        import pygame

        try:
            if self._window is None:
                pygame.init()
                self._window = pygame.display.set_mode(self._size)
                pygame.display.set_caption(self._title)
                self._draw_hint(self._window)

            while True:
                event = pygame.event.wait(100)
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    self.close()
                    raise TargetSelectionCancelled("Target window closed.")
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    return x * 800.0 / self._size[0], y * 600.0 / self._size[1]
        finally:
            if not self._persistent:
                self.close()

    def close(self) -> None:
        """Close the click window and release Pygame."""
        import pygame

        pygame.quit()
        self._window = None

    def _draw_hint(self, window) -> None:
        """Draw the hint if a font is available."""
        import pygame

        window.fill((245, 245, 245))
        try:
            font = pygame.font.Font(None, 24)
            hint = font.render("Click a target or press Escape to close.", True, (0, 0, 0))
            window.blit(hint, (12, 12))
        except pygame.error:
            pass

        pygame.display.flip()
