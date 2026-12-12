import pygame
import time

class Figure(pygame.sprite.Sprite):
    def __init__(self, game_field, bricks_list):
        super().__init__()
        self.bricks_list = bricks_list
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
        self.color = (255, 0, 0)

        self.image = pygame.Surface((50, 50))
        self.image.fill((self.color))

        self.rect = pygame.Rect(self.x_pos*50, self.y_pos*50, 50, 50)

    #Func for moving figure along the x-axis
    def move_x(self, key):
        if key == pygame.K_a:
            if self.x_pos - 1 >= 0:
                try:
                    self.game_field[self.y_pos][self.x_pos-1] = 1
                except IndexError:
                    pass
                else:
                    self.x_pos -= 1

        elif key == pygame.K_d:
            try:
                self.game_field[self.y_pos][self.x_pos+1] = 1
            except IndexError:
                pass
            else:
                self.x_pos += 1


    #Func for moving figure along the y-axis
    def move_y(self):
        self.cur_time = time.time()

        if self.cur_time - self.last_fall_time > self.fall_interval:
            self.last_fall_time = self.cur_time

            try:
                self.game_field[self.y_pos+1][self.x_pos] = 1
            except IndexError:
                self.flag = True
            else:
                self.y_pos += 1


    #Getting events from main game loop
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.move_x(event.key)


    #Making new rect for the figure after getting its new coords
    def rect_update(self):
        self.rect = pygame.Rect(self.x_pos*50, self.y_pos*50, 50, 50)


    def update(self, events):
        self.handle_events(events)
        self.move_y()
        self.rect_update()

        if self.flag:
            self.bricks_list.append([self.rect, self.color])
            self.kill()