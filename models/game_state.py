"""Model: the mutable state of a game session - score, lives and active sprites."""
import pygame


class GameState:
    def __init__(self, settings):
        self.settings = settings
        self.score = 0
        self.lives = settings.starting_lives
        self.bullets = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()

    def add_score(self, points):
        self.score += points

    def lose_life(self):
        self.lives -= 1

    @property
    def is_game_over(self):
        return self.lives <= 0
