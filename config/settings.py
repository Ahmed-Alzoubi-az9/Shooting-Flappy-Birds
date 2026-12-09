#Name:Ahmed Rebhi Alzou'bi        Id:146473
"""Application configuration: screen setup, gameplay tuning, and asset paths."""
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES_DIR = os.path.join(BASE_DIR, "assets", "images")
SOUNDS_DIR = os.path.join(BASE_DIR, "assets", "sounds")


class Settings:
    """Holds fixed configuration values used across the game."""

    def __init__(self):
        # Window
        self.screen_width = 900
        self.screen_height = 650
        self.caption = "Shooting Flappy Birds"
        self.fps = 60

        # Gameplay tuning
        self.bird_points = 1
        self.starting_lives = 3
        self.max_bullets = 3
        self.bullet_speed = 5.5
        self.ship_speed = 10
        self.bird_min_speed = 0.5
        self.bird_max_speed = 0.6
        self.bird_spawn_chance = 2      # out of bird_spawn_range, checked every frame
        self.bird_spawn_range = 350
        self.bird_min_y = 75
        self.bird_max_y_margin = 120    # birds spawn within screen_height - this margin

        # Audio
        self.music_volume = 0.3

        # Image assets
        self.icon_image = os.path.join(IMAGES_DIR, "icon.png")
        self.background_image = os.path.join(IMAGES_DIR, "background.png")
        self.start_background_image = os.path.join(IMAGES_DIR, "start_background.jpg")
        self.start_button_image = os.path.join(IMAGES_DIR, "start_button.png")
        self.ship_image = os.path.join(IMAGES_DIR, "player.png")
        self.bullet_image = os.path.join(IMAGES_DIR, "bullet.png")
        self.bird_images = [os.path.join(IMAGES_DIR, f"bird_{i}.png") for i in range(1, 6)]

        # Sound assets
        self.shoot_sound = os.path.join(SOUNDS_DIR, "shoot.wav")
        self.hit_sound = os.path.join(SOUNDS_DIR, "hit.wav")
        self.background_music = os.path.join(SOUNDS_DIR, "background_music.mp3")
