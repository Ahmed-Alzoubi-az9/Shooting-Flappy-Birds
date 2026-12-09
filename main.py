import pygame
from pygame import mixer

from config.settings import Settings
from utils.loader import AssetLoader
from controllers.start_controller import StartController
from controllers.game_controller import GameController


def _play_background_music(settings):
    mixer.music.load(settings.background_music)
    mixer.music.set_volume(settings.music_volume)
    mixer.music.play(-1)


def run_game():
    pygame.init()

    settings = Settings()
    loader = AssetLoader()

    screen = pygame.display.set_mode((settings.screen_width, settings.screen_height))
    pygame.display.set_caption(settings.caption)
    pygame.display.set_icon(loader.load_image(settings.icon_image))

    # Music starts here, before the start screen, matching the original game.
    _play_background_music(settings)

    StartController(screen, settings, loader).run()
    GameController(screen, settings, loader).run()


if __name__ == "__main__":
    run_game()
