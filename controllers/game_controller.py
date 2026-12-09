"""Controller: the main gameplay loop - input, updates, collisions, spawning."""
import sys
import random
import pygame

from models.ship import Ship
from models.bird import Bird
from models.bullet import Bullet
from models.game_state import GameState
from views.game_view import GameView


class GameController:
    def __init__(self, screen, settings, loader):
        self.screen = screen
        self.settings = settings
        self.loader = loader
        self.screen_rect = screen.get_rect()

        self.game_state = GameState(settings)
        self.ship = Ship(settings, loader.load_image(settings.ship_image), self.screen_rect)
        self.view = GameView(screen, settings, loader)

        self.fps = settings.fps
        self.clock = pygame.time.Clock()

    def run(self):
        """The main game loop: runs until the player quits or runs out of lives.

        Order matches the original game: handle input, resolve collisions and
        draw the current frame, THEN advance everyone's position for the next
        frame, THEN maybe spawn a bird. The frame rate is capped so entity
        speeds (expressed as pixels-per-frame) play at a consistent pace
        instead of racing ahead on faster machines.
        """
        while True:
            self._check_events()
            self._handle_collisions()
            self.view.render(self.ship, self.game_state)
            self._advance_positions()
            self._maybe_spawn_bird()
            self.clock.tick(self.fps)

    # -- Input -----------------------------------------------------------
    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._on_keydown(event.key)
            elif event.type == pygame.KEYUP:
                self._on_keyup(event.key)

    def _on_keydown(self, key):
        if key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif key == pygame.K_UP:
            self.ship.moving_up = True
        elif key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif key == pygame.K_SPACE:
            self._fire_bullet()

    def _on_keyup(self, key):
        if key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif key == pygame.K_UP:
            self.ship.moving_up = False
        elif key == pygame.K_DOWN:
            self.ship.moving_down = False

    def _fire_bullet(self):
        if len(self.game_state.bullets) < self.settings.max_bullets:
            self.loader.load_sound(self.settings.shoot_sound).play()
            bullet_image = self.loader.load_image(self.settings.bullet_image)
            self.game_state.bullets.add(Bullet(self.settings, bullet_image, self.ship.rect))

    # -- Update ------------------------------------------------------------
    def _advance_positions(self):
        self.ship.update()
        self.game_state.bullets.update()
        self.game_state.birds.update()

    def _maybe_spawn_bird(self):
        if random.randint(0, self.settings.bird_spawn_range) < self.settings.bird_spawn_chance:
            bird_image = self.loader.load_image(random.choice(self.settings.bird_images))
            self.game_state.birds.add(Bird(self.settings, bird_image, self.screen_rect))

    def _handle_collisions(self):
        # Bullets that fly off the right edge of the screen are discarded.
        for bullet in list(self.game_state.bullets):
            if bullet.rect.right >= self.settings.screen_width:
                self.game_state.bullets.remove(bullet)

        # Bullet-bird collisions score points.
        collisions = pygame.sprite.groupcollide(
            self.game_state.bullets, self.game_state.birds, True, True
        )
        if collisions:
            self.loader.load_sound(self.settings.hit_sound).play()
            for _ in collisions:
                self.game_state.add_score(self.settings.bird_points)

        # Ship-bird collisions cost a life.
        hit_birds = pygame.sprite.spritecollide(self.ship, self.game_state.birds, True)
        for _ in hit_birds:
            self.loader.load_sound(self.settings.hit_sound).play()
            self.game_state.lose_life()
            if self.game_state.is_game_over:
                print("Game Over")
                sys.exit()
