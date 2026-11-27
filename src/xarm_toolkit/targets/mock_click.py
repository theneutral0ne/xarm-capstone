import logging

import pygame

from .target_source import TargetSelectionCancelled, TargetSource

logger = logging.getLogger(__name__)


class MockClickTarget(TargetSource):
    """Read mouse clicks and return coordinates in the shared pixel space."""

    def __init__(self, title: str = "xArm target", window_size: tuple[int, int] = (800, 600)) -> None:
        """Set the click window's title and size.

        Args:
            title: Text in the window title bar.
            window_size: Window width and height in pixels.

        Raises:
            ValueError: Either window dimension is zero or negative.
        """
        if window_size[0] <= 0 or window_size[1] <= 0:
            raise ValueError("Window dimensions must be positive.")

        self._title = title
        self._size = window_size
        if window_size != (800, 600):
            logger.warning("Click coordinates will be scaled to 800 by 600.")

    def get_target(self) -> tuple[float, float]:
        """Open the window and wait for a click.

        Returns:
            The clicked x and y in the shared pixel space.

        Raises:
            TargetSelectionCancelled: The user closes the window or presses Escape.
        """
        pygame.init()
        try:
            window = pygame.display.set_mode(self._size)
            pygame.display.set_caption(self._title)
            self._draw_hint(window)
            clock = pygame.time.Clock()
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                        raise TargetSelectionCancelled("Target window closed.")
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        x, y = event.pos
                        return x * 800.0 / self._size[0], y * 600.0 / self._size[1]

                clock.tick(60)
        finally:
            pygame.quit()

    def _draw_hint(self, window: pygame.Surface) -> None:
        """Draw the hint if a font is available."""
        window.fill((245, 245, 245))
        try:
            font = pygame.font.Font(None, 24)
            hint = font.render("Click a target or press Escape to close.", True, (0, 0, 0))
            window.blit(hint, (12, 12))
        except pygame.error:
            pass

        pygame.display.flip()
