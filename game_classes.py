import pygame
from figure_classes import Figure, I, O, T, S, Z, J, L
from random import sample
import time

class GameStatus:
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((500, 1000))

        # Sound
        self.sound_volume = 0.2

        self.game_music = pygame.mixer.Sound('Sounds/game music.mp3')
        self.menu_music = pygame.mixer.Sound('Sounds/menu music.mp3')

        # Game status
        self.game_over = False
        self.game_closed = False


    def play_music(self, cur_music):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(cur_music)
            pygame.mixer.music.set_volume(self.sound_volume)
            pygame.mixer.music.play(-1)
        except pygame.error as e:
            print(f'Cant play {cur_music}, error: {e}')




class Game:
    def __init__(self, game_state):
        # State and settings from GameStatus
        self.game_state = game_state

        # Main params
        self.field = [[0] * 10 for i in range(20)]
        self.clock = game_state.clock

        # Music
        self.row_clear_sound = pygame.mixer.Sound('Sounds/line cleared.mp3')
        self.row_clear_sound.set_volume(self.game_state.sound_volume)

        # Tetris
        self.figures_lst = [I, O, T, S, Z, J, L]
        self.sample_lst = sample(self.figures_lst, len(self.figures_lst))
        self.lst_indx = 0

        self.cur_figure = self.sample_lst[self.lst_indx](self.field, self.game_state.sound_volume)
        self.figures_group = pygame.sprite.Group()
        self.figures_group.add(self.cur_figure)

        # Figure movement while holding
        self.figure_move_interval = 6

        # Time when click becomes holding
        self.hold_delay = 300


    def draw_stripes(self):
        for y in range(0, 1001, 50):
            pygame.draw.line(self.game_state.screen, (255, 255, 255), (0, y), (1000, y), 1)

        for x in range(0, 501, 50):
            pygame.draw.line(self.game_state.screen, (255, 255, 255), (x, 0), (x, 1000), 1)


    def render_bricks(self):
        colors = {
            1: (0, 240, 240),  # I
            2: (240, 240, 0),  # O
            3: (160, 0, 240),  # T
            4: (0, 240, 0),  # S
            5: (240, 0, 0),  # Z
            6: (0, 0, 240),  # J
            7: (240, 160, 0),  # L
        }

        for y in range(len(self.field)):
            for x in range(len(self.field[y])):
                if self.field[y][x] != 0:
                    figure_rect = pygame.Rect(x * 50, y * 50, 50, 50)
                    pygame.draw.rect(self.game_state.screen, colors[abs(self.field[y][x])], figure_rect)


    # Checks if line must be deleted
    def check_rows(self, game_field):
        full_rows = []

        for indx in range(len(game_field) - 1, -1, -1):
            if all(i > 0 for i in game_field[indx]):
                full_rows.append(indx)
        if full_rows:
            for indx in sorted(full_rows, reverse=True):
                del game_field[indx]

            for _ in range(len(full_rows)):
                game_field.insert(0, [0] * 10)

            try:
                self.row_clear_sound.play()
            except pygame.error as e:
                print(f'Cant play {self.row_clear_sound}, error: {e}')


    # Makes field's elems positive
    def update_field_elems(self, game_field):
        for y in range(len(game_field)):
            for x in range(len(game_field[y])):
                game_field[y][x] = abs(game_field[y][x])


    # Generates new random figure's array
    def generate_array(self, all_figures, smpl_lst):
        new_array = None

        while True:
            new_array = sample(all_figures, len(all_figures))
            if new_array[0] != smpl_lst[-1]:
                break

        return new_array


    # Check game's status
    def check_game_condition(self):
        for y in range(4):
            for x in range(4, 7):
                if self.field[y][x] > 0:
                    print('check_game_condition: False')
                    return True

        return False


    # Lose screen
    def lose_screen(self):
        exit = False

        while True:
            events = pygame.event.get()
            dt = self.clock.tick(60)

            for event in events:
                # If player quite

                if event.type == pygame.QUIT:
                    pygame.quit()
                    self.game_state.game_closed = True
                    exit = True
                    break

                # If player skip lose screen
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        exit = True

            if exit:
                break

            print('Lose screen is active')


    # Main game loop
    def game_loop(self):
        press_time = 0
        figure_amount = 0

        # Set game music
        game_music = 'Sounds/game music.mp3'
        self.game_state.play_music(game_music)

        while not self.game_state.game_over:
            dt = self.clock.tick(60) / 1000.0
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    self.game_state.game_closed = True
                    break

                if event.type == pygame.KEYDOWN:
                    if self.cur_figure.alive():
                        press_time = pygame.time.get_ticks()
                        self.cur_figure.move_x(event.key)

            # Checking if game is closed
            if self.game_state.game_closed:
                pygame.quit()
                break

            self.game_state.screen.fill((0, 0, 0))

            # Updating current figure
            if not self.cur_figure.alive():
                self.update_field_elems(self.field)
                self.check_rows(self.field)

                self.lst_indx += 1
                if self.lst_indx == len(self.sample_lst):
                    self.lst_indx = 0
                    self.sample_lst = self.generate_array(self.figures_lst, self.sample_lst)

                    self.cur_figure = self.sample_lst[self.lst_indx](self.field, self.game_state.sound_volume)
                    self.figures_group.add(self.cur_figure)

                else:
                    self.cur_figure = self.sample_lst[self.lst_indx](self.field, self.game_state.sound_volume)
                    self.figures_group.add(self.cur_figure)

                # Checking if player has lost
                if self.check_game_condition():
                    self.game_state.game_over = True
                    print('game_over')
                    self.lose_screen()
                    break

            self.figures_group.update(events)

            keys = pygame.key.get_pressed()

            cur_time = pygame.time.get_ticks()

            if cur_time - press_time > self.hold_delay:
                if keys[pygame.K_a]:
                    figure_amount += 1
                    if figure_amount == self.figure_move_interval:
                        figure_amount = 0
                        self.cur_figure.move_x(pygame.K_a)
                elif keys[pygame.K_d]:
                    figure_amount += 1
                    if figure_amount == self.figure_move_interval:
                        figure_amount = 0
                        self.cur_figure.move_x(pygame.K_d)

            # Update figures positions and Render them all
            self.render_bricks()

            # Drawing field stripes
            self.draw_stripes()

            print(f'Game loop: working | game over: {self.game_state.game_over}')

            pygame.display.update()




class Menu:
    def __init__(self, game_state):
        # State and settings from GameStatus
        self.game_state = game_state

        # Main params
        self.clock = game_state.clock

    def menu_loop(self):
        # Set game music
        menu_music = 'Sounds/menu music.mp3'
        self.game_state.play_music(menu_music)

        while self.game_state.game_over:
            dt = self.clock.tick(60) / 1000.0
            events = pygame.event.get()

            if not self.game_state.game_over:
                break

            for event in events:
                if not self.game_state.game_over:
                    break

                if event.type == pygame.QUIT:
                    pygame.quit()
                    self.game_state.game_closed = True
                    break

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.game_state.game_over = False
                        break

            # Checking if game is closed
            if self.game_state.game_closed:
                pygame.quit()
                break

            self.game_state.screen.fill((0, 0, 0))

            print(f'Menu loop: working | game status: {self.game_state.game_over}')

            pygame.display.update()