"""Small caching wrapper around pygame's asset loading calls.

Keeping asset I/O behind one class means models and views never call
pygame.image.load / mixer.Sound directly, and each file is only read once.
"""
import pygame
from pygame import mixer


class AssetLoader:
    def __init__(self):
        self._images = {}
        self._sounds = {}

    def load_image(self, path):
        if path not in self._images:
            self._images[path] = pygame.image.load(path)
        return self._images[path]

    def load_sound(self, path):
        if path not in self._sounds:
            self._sounds[path] = mixer.Sound(path)
        return self._sounds[path]
