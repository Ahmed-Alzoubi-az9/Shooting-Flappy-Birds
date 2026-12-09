"""Model: an enemy bird that drifts in from the right edge of the screen."""
import random
from pygame.sprite import Sprite


class Bird(Sprite):
    def __init__(self, settings, image, screen_rect):
        super().__init__()
        self.settings = settings
        self.image = image
        self.rect = self.image.get_rect()
        self.screen_rect = screen_rect

        self.rect.right = screen_rect.right
        self.rect.centery = random.randint(
            settings.bird_min_y, settings.screen_height - settings.bird_max_y_margin
        )
        self.x_speed = random.uniform(settings.bird_min_speed, settings.bird_max_speed)

    def update(self):
        self.rect.x -= self.x_speed
        if self.rect.right < 0:
            self.kill()
