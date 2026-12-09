"""Model: the player-controlled ship."""
import pygame


class Ship:
    def __init__(self, settings, image, screen_rect):
        self.settings = settings
        self.image = image
        self.rect = self.image.get_rect()
        self.screen_rect = screen_rect

        self.rect.centery = self.screen_rect.centery
        self.rect.left = self.screen_rect.left

        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def update(self):
        """Move the ship one step according to its current direction flags."""
        speed = self.settings.ship_speed
        if self.moving_right and self.rect.right <= self.screen_rect.right:
            self.rect.centerx += speed
        elif self.moving_left and self.rect.left > 0:
            self.rect.centerx -= speed
        elif self.moving_up and self.rect.top > 0:
            self.rect.top -= speed
        elif self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.top += speed
