"""Model: a bullet fired by the ship."""
from pygame.sprite import Sprite


class Bullet(Sprite):
    def __init__(self, settings, image, ship_rect):
        super().__init__()
        self.settings = settings
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.centery = ship_rect.centery
        self.rect.right = ship_rect.right
        self.x = float(self.rect.x)
        self.speed = settings.bullet_speed

    def update(self):
        self.x += self.speed
        self.rect.x = self.x
