"""Controller: drives the start screen loop until the player clicks Start."""
import sys
import pygame

from views.start_view import StartView


class StartController:
    def __init__(self, screen, settings, loader):
        self.view = StartView(screen, settings, loader)
        self.fps = settings.fps
        self.clock = pygame.time.Clock()

    def run(self):
        """Block until the player clicks the start button (or quits)."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.view.start_button_rect.collidepoint(pygame.mouse.get_pos()):
                        return

            self.view.render()
            self.clock.tick(self.fps)
