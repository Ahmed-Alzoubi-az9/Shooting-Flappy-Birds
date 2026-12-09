"""View: renders the start screen (background + start button)."""
import pygame


class StartView:
    def __init__(self, screen, settings, loader):
        self.screen = screen

        self.background = pygame.transform.scale(
            loader.load_image(settings.start_background_image),
            (settings.screen_width, settings.screen_height),
        )

        self.start_button_image = loader.load_image(settings.start_button_image)
        self.start_button_rect = self.start_button_image.get_rect()
        self.start_button_rect.centerx = screen.get_rect().centerx
        self.start_button_rect.centery = screen.get_rect().centery + 100

    def render(self):
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.start_button_image, self.start_button_rect)
        pygame.display.flip()
