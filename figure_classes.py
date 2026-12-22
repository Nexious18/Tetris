import pygame
import time


class Figure(pygame.sprite.Sprite):
    def __init__(self, game_field, sound_volume):
        super().__init__()
        #Flag for checking if figure must be killed
        self.flag = False

        #Position
        self.position = [[0, 5], [0, 4],
                         [1, 5], [1, 4]]

        #Game field
        self.game_field = game_field

        #Time
        self.last_fall_time = 0
        self.cur_time = time.time()
        self.fall_interval = 0.5

        #Figure color
        self.color = -1

        #Pygame's image and rect
        self.image = pygame.Surface((50, 50))
        self.rect = self.image.get_rect()

        # Sounds
        self.move_sound = pygame.mixer.Sound('Sounds/move figure.wav')
        self.move_sound.set_volume(sound_volume)

        self.rotate_sound = pygame.mixer.Sound('Sounds/rotate figure.wav')
        self.rotate_sound.set_volume(sound_volume)

        self.land_sound = pygame.mixer.Sound('Sounds/figure landed.wav')
        self.land_sound.set_volume(sound_volume)

    #Func for moving figure along the x-axis
    def move_x(self, key):
        ratio = None

        if key == pygame.K_a:
            ratio = -1
        elif key == pygame.K_d:
            ratio = 1

        if ratio != None:
            #Checks if new figure pos are correct
            if all(0 <= i[1] + ratio < len(self.game_field[0]) for i in self.position):

                #Delete all current figure pos to check its future pos
                for pos in self.position:
                    self.game_field[pos[0]][pos[1]] = 0

                #Cheks if figure's new positions haven't been taken
                if all(self.game_field[i[0]][i[1]+ratio] == 0 for i in self.position):
                    #Updating figure's positions
                    self.position = [[i[0], i[1]+ratio] for i in self.position]
                    for pos in self.position:
                        self.game_field[pos[0]][pos[1]] = self.color

                    try:
                        self.move_sound.play()

                    except pygame.error as e:
                        print(f'Cant play {self.move_sound} | error: {e}')

                else:
                    for pos in self.position:
                        self.game_field[pos[0]][pos[1]] = self.color


    #Func for moving figure along the y-axis
    def move_y(self):
        self.cur_time = time.time()

        #Checking if it's time to move down
        if self.cur_time - self.last_fall_time > self.fall_interval:
            self.last_fall_time = self.cur_time

            #Checking if new figure pos are valid
            if all(0 <= i[0]+1 < len(self.game_field) for i in self.position):

                #Delete all current figure pos to check its future pos
                for pos in self.position:
                    self.game_field[pos[0]][pos[1]] = 0

                #Checking if new pos haven't been taken
                if all(self.game_field[i[0]+1][i[1]] == 0 for i in self.position):
                    self.position = [[i[0]+1, i[1]] for i in self.position]
                    for pos in self.position:
                        self.game_field[pos[0]][pos[1]] = self.color

                else:
                    for pos in self.position:
                        self.game_field[pos[0]][pos[1]] = self.color
                    self.flag = True
            else:
                self.flag = True


    def check_position(self, rotated_pos, wall_kick):
        # A new array of new bricks pos
        new_pos = [[y + wall_kick[0], x + wall_kick[1]] for y, x in rotated_pos]

        # Checking if new positions are valid
        for pos in new_pos:
            if 0 <= pos[1] < len(self.game_field[0]) and 0 <= pos[0] < len(self.game_field):
                continue
            else:
                return False

        # Checking if new positions are occupied
        for pos in new_pos:
            if self.game_field[pos[0]][pos[1]] != 0:
                return False

        # Deleting old positions
        for pos in self.position:
            self.game_field[pos[0]][pos[1]] = 0

        self.position = new_pos

        # Changing old positions to new ones
        for pos in self.position:
            self.game_field[pos[0]][pos[1]] = self.color

        try:
            self.rotate_sound.play()

        except pygame.error as e:
            print(f'Cant play {self.move_sound} | error: {e}')

        return True


    def rotate(self, key):
        if key == pygame.K_c:
            # Moving figure to the 0,0
            min_y = min(y[0] for y in self.position)
            min_x = min(x[0] for x in self.position)

            new_position = [[-(x - min_x), y - min_y] for y, x in self.position]

            # Rotating figure
            new_min_y = min(y[0] for y in new_position)
            new_min_x = min(x[0] for x in new_position)
            edited_pos = [[y - new_min_y, x - new_min_x] for y, x in new_position]

            # Getting figure back
            rotated_pos = [[y + min_y, x + min_x] for y, x in edited_pos]

            # Trying to correct the figure's pos
            kicks = [
                (0, 0),
                (0, -1), (0, 1),
                (0, -2), (0, 2),
                (-1, 0),
                (-1, -1), (-1, 1),
                (-2, 0),
                (0, -3), (0, 3),
            ]
            for kick in kicks:
                if self.check_position(rotated_pos, kick):
                    break


    def change_falling_speed(self, key):
        if key == pygame.K_SPACE:
            self.fall_interval = 0.05


    #Getting events from main game loop
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.change_falling_speed(event.key)
                self.rotate(event.key)


    def update(self, events):
        self.handle_events(events)
        self.move_y()

        if self.flag:
            self.land_sound.play()
            self.kill()


class I(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        # I color
        self.color = -1

        # Position
        self.position = [[0, 5],
                         [1, 5],
                         [2, 5],
                         [3, 5]]


class O(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        #0 color
        self.color = -2

        #Position
        self.position = [[0, 5], [0, 4],
                         [1, 5], [1, 4]]


    def rotate(self, key):
        pass


class T(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        #T color
        self.color = -3

        #Position
        self.position = [[0, 5],
                         [1, 4], [1, 5], [1, 6]]


class S(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        # S position
        self.color = -4

        # Position
        self.position = [[0, 5], [0, 6],
                         [1, 4], [1, 5]]


class Z(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        # Z color
        self.color = -5

        # Position
        self.position = [[0, 4], [0, 5],
                         [1, 5], [1, 6]]


class J(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        # J color
        self.color = -6

        # Position
        self.position = [[0, 5],
                         [1, 5],
                         [2, 4], [2, 5]]


class L(Figure):
    def __init__(self, game_field, sound_volume):
        super().__init__(game_field, sound_volume)

        # L color
        self.color = -7

        # Position
        self.position = [[0, 5],
                         [1, 5],
                         [2, 5], [2, 6]]