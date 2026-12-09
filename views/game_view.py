"""View: renders the game screen - background, sprites, and the score/lives HUD."""
import pygame


class GameView:
    def __init__(self, screen, settings, loader):
        self.screen = screen
        self.screen_rect = screen.get_rect()

        self.background = pygame.transform.scale(
            loader.load_image(settings.background_image),
            (settings.screen_width, settings.screen_height),
        )

        self.font = pygame.font.SysFont("Ink Free", 32)
        self.text_color = (40, 40, 40)

    def render(self, ship, game_state):
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(ship.image, ship.rect)
        game_state.bullets.draw(self.screen)
        game_state.birds.draw(self.screen)
        self._draw_score(game_state.score)
        self._draw_lives(game_state.lives)
        pygame.display.flip()

    def _draw_score(self, score):
        score_str = "{:,}".format(int(round(score)))
        score_image = self.font.render("Score: " + score_str, True, self.text_color)
        score_rect = score_image.get_rect()
        score_rect.right = self.screen_rect.right - 20
        score_rect.top = 20
        self.screen.blit(score_image, score_rect)

    def _draw_lives(self, lives):
        lives_image = self.font.render("Lives: " + str(lives), True, self.text_color)
        lives_rect = lives_image.get_rect()
        lives_rect.left = self.screen_rect.left + 20
        lives_rect.top = 20
        self.screen.blit(lives_image, lives_rect)
