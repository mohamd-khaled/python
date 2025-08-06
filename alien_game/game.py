import sys
import pygame
from time import sleep
from game_state import GameState
from setting import setting
from ship import ship
from bullet import bullet
from alien import alien
from button import button
from scoreboard import scoreboard
from shipicon import shipicon
class alien_invasion:

    def __init__(self):
        
        pygame.init()  #to start the game
        self.clock = pygame.time.Clock() #clock used to control the fps
        self.setting = setting()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.setting.width = self.screen.get_rect().width
        self.setting.height = self.screen.get_rect().height #display dimension for game
        pygame.display.set_caption("Alien Invasion") #word that appear when start
        self.ship = ship(self)
        self.shipicon = shipicon(self)
        self.state = GameState(self)
        self.bullet = pygame.sprite.Group()
        self.alien = pygame.sprite.Group()
        self.game_active = False
        self.button = button(self, "Play")
        self.scoreboard = scoreboard(self)

        self.create_fleet()

    def Run_Game(self):

        while True:
            self.check_event()
            self.update_screen()
            if self.game_active: 
                self.ship.update()
                self.bullet_update()
                self.update_alien()
            self.check_fleet_edge()
            self.clock.tick(60) #the fps for game

    def update_screen(self):
        self.screen.fill(self.setting.bg_color) #set the background
        
        for bullet in self.bullet.sprites():
            bullet.draw_bullet()
        self.ship.blitme() #draw ship
        self.alien.draw(self.screen)
        self.scoreboard.show_score()
        if not self.game_active:
            self.button.draw_button()
        pygame.display.flip() #update the screen         
    
    def check_event(self):
        for event in pygame.event.get():  #get the inputs from user (button press, mouse click etc)
            if event.type == pygame.QUIT: #if event is Quit close the game
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self.check_keydown_event(event)
            elif event.type == pygame.KEYUP:
                self.check_keyup_event(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self.check_button(mouse_pos)


    def check_keydown_event(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True

        elif event.key == pygame.K_q:
            sys.exit()
        

    def check_keyup_event(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def fire_bullet(self):
        if len(self.bullet) < self.setting.bullet_allowed:
            new_bullet = bullet(self)
            self.bullet.add(new_bullet)
        
    def bullet_update(self):
        self.bullet.update()
        for bullet in self.bullet.copy():
            if bullet.rect.bottom <= 0:
                self.bullet.remove(bullet)
        collision = pygame.sprite.groupcollide(self.bullet, self.alien, True, True)
        if not self.alien:
            self.bullet.empty()
            self.create_fleet()
        
        if collision:
            for alien in collision.values():
                self.state.score += self.setting.alien_point * len(alien)
            self.scoreboard.prep_score()
            self.scoreboard.check_high_score()
             
    def create_fleet(self):
        show_alien = alien(self)
        alien_width , alien_height = show_alien.rect.size
        current_x , current_y = alien_width , 50 + alien_height
        while current_y < (self.setting.height - 5 * alien_height):
            while current_x < (self.setting.width - 2 * alien_width):
                new_alien = alien(self)
                new_alien.x = current_x
                new_alien.rect.x = current_x
                new_alien.rect.y = current_y
                self.alien.add(new_alien)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2.5 * alien_height

    def update_alien(self):
        self.alien.update()
        if pygame.sprite.spritecollideany(self.ship, self.alien):
            self.ship_hit()
        self.check_alien_bottom()

    def check_fleet_edge(self):
        for alien in self.alien.sprites():
            if alien.check_edges():
                self.change_fleet_direction()
                break

    def change_fleet_direction(self):
        for alien in self.alien.sprites():
            alien.rect.y += self.setting.fleet_drop_speed
        self.setting.fleet_direction *= -1

    def ship_hit(self):
        if self.state.ships_left:
            self.state.ships_left -= 1
            self.scoreboard.prep_ship()

            self.bullet.empty()
            self.alien.empty()

            self.create_fleet()
            self.ship.center_ship()

            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def check_alien_bottom(self):
        for alien in self.alien.sprites():
            if alien.rect.bottom >= self.setting.height:
                self.ship_hit()
                break

    def check_button(self, mouse_pos):
        button_clicked = self.button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self.state.reset_state()
            self.game_active = True
            self.bullet.empty()
            self.alien.empty()
            self.scoreboard.prep_score()
            self.scoreboard.prep_ship()


            self.create_fleet()
            self.ship.center_ship()
            pygame.mouse.set_visible(False)

if __name__ == "__main__":
    ai = alien_invasion()
    ai.Run_Game()
    
