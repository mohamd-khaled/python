import pygame
from pygame.sprite import Group
from shipicon import shipicon

class scoreboard:
    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.setting = ai_game.setting
        self.state = ai_game.state

        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        self.prep_score()
        self.prep_high_score()
        self.prep_ship()

    def prep_score(self):
        score_str = str(self.state.score)
        self.score_image = self.font.render(score_str, True, self.text_color, self.setting.bg_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        high_score = round(self.state.high_score, -1)
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color, self.setting.bg_color)

        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.shipicons.draw(self.screen)


    def check_high_score(self):
        if self.state.score > self.state.high_score:
            self.state.high_score = self.state.score
            self.prep_high_score()

    def prep_ship(self):
        self.shipicons = Group()
        for ship_no in range(self.state.ships_left):
            ship = shipicon(self.ai_game)
            ship.rect.x = 10 + ship_no * ship.rect.width
            ship.rect.y = 10
            self.shipicons.add(ship)