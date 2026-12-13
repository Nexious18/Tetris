import pygame
import time


class Figure(pygame.sprite.Sprite):
    def __init__(self, game_field):
        super().__init__()
        #Flag for checking if figure must be killed
        self.flag = False

        #Position
        self.y_pos = 0
        self.x_pos = 5

        #Start figure pos
        self.game_field = game_field
        self.game_field[self.y_pos][self.x_pos] = 1

        #Time
        self.last_fall_time = 0
        self.cur_time = time.time()
        self.fall_interval = 0.5

        #Pygame
        self.color = -1

        self.image = pygame.Surface((50, 50))
        self.image.fill((self.color))

        self.rect = pygame.Rect(self.x_pos*50, self.y_pos*50, 50, 50)

    #Func for moving figure along the x-axis
    def move_x(self, key):
        if key == pygame.K_a:
            if self.x_pos - 1 >= 0:
                try:
                    if self.game_field[self.y_pos][self.x_pos - 1] == 0:
                        # Deleting last figure pos
                        self.game_field[self.y_pos][self.x_pos] = 0
                        # New x pos
                        self.x_pos -= 1
                        # New figure pos
                        self.game_field[self.y_pos][self.x_pos] = self.color
                    else:
                        pass
                except IndexError:
                    pass

        elif key == pygame.K_d:
            try:
                if self.game_field[self.y_pos][self.x_pos+1] == 0:
                    #Deleting last figure pos
                    self.game_field[self.y_pos][self.x_pos] = 0
                    #New x pos
                    self.x_pos += 1
                    #New figure pos
                    self.game_field[self.y_pos][self.x_pos] = self.color
                else:
                    pass
            except IndexError:
                pass



    #Func for moving figure along the y-axis
    def move_y(self):
        self.cur_time = time.time()

        if self.cur_time - self.last_fall_time > self.fall_interval:
            self.last_fall_time = self.cur_time

            try:
                if self.game_field[self.y_pos+1][self.x_pos] == 0:
                    #Cleaning last figure position
                    self.game_field[self.y_pos][self.x_pos] = 0
                    #New y_pos
                    self.y_pos += 1
                    #Adding new figure pos
                    self.game_field[self.y_pos][self.x_pos] = self.color
                else:
                    self.flag = True

            except IndexError:
                self.flag = True


    def change_falling_speed(self, key):
        if key == pygame.K_SPACE:
            self.fall_interval = 0.05


    #Getting events from main game loop
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.move_x(event.key)
                self.change_falling_speed(event.key)


    #Making new rect for the figure after getting its new coords
    def rect_update(self):
        self.rect = pygame.Rect(self.x_pos*50, self.y_pos*50, 50, 50)


    def update(self, events):
        self.handle_events(events)
        self.move_y()
        self.rect_update()

        if self.flag:
            self.kill()