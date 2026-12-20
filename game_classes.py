import pygame
from figure_classes import Figure, I, O, T, S, Z, J, L
from random import sample

class GameStatus:
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((500, 1000))
        self.sound_volume = 0.2
        self.game_over = False


class Game:
    def __init__(self, game_state):
        # State and settings from GameStatus
        self.game_state = game_state

        # Main params
        self.field = [[0] * 10 for i in range(20)]
        self.clock = game_state.clock

        # Music
        pygame.mixer.music.load('Sounds/Main music.mp3')
        pygame.mixer.music.set_volume(self.game_state.sound_volume)
        pygame.mixer.music.play()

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
        row_clear_sound = pygame.mixer.Sound('Sounds/Lines Cleared.mp3')
        row_clear_sound.set_volume(self.game_state.sound_volume)

        for indx in range(len(game_field) - 1, -1, -1):
            if all(i > 0 for i in game_field[indx]):
                full_rows.append(indx)
        if full_rows:
            for indx in sorted(full_rows, reverse=True):
                del game_field[indx]

            for _ in range(len(full_rows)):
                game_field.insert(0, [0] * 10)

            row_clear_sound.play()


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
                if self.field[y][x] != 0:
                    return False

        return True


    # Main game loop
    def game_loop(self):
        # Figures
        figures_lst = self.figures_lst
        sample_lst = self.sample_lst
        lst_indx = self.lst_indx

        cur_figure = self.cur_figure
        figures_group = self.figures_group

        # Time
        cur_time = 0
        press_time = 0


        # Figure movement while holding
        figure_amount = 0

        while not self.game_state.game_over:
            # Checking if player has lost
            if self.check_game_condition():
                self.game_state.game_over = True
                break

            dt = self.clock.tick(60) / 1000.0
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()

                if event.type == pygame.KEYDOWN:
                    if self.cur_figure.alive():
                        press_time = pygame.time.get_ticks()
                        self.cur_figure.move_x(event.key)

            self.game_state.screen.fill((0, 0, 0))

            # Updating current figure
            if not cur_figure.alive():
                self.update_field_elems(self.field)
                self.check_rows(self.field)

                lst_indx += 1
                if lst_indx == len(sample_lst):
                    lst_indx = 0
                    sample_lst = self.generate_array(figures_lst, sample_lst)

                    cur_figure = sample_lst[lst_indx](self.field, self.game_state.sound_volume)
                    figures_group.add(cur_figure)

                else:
                    cur_figure = sample_lst[lst_indx](self.field, self.game_state.sound_volume)
                    figures_group.add(cur_figure)

            figures_group.update(events)

            keys = pygame.key.get_pressed()

            cur_time = pygame.time.get_ticks()

            if cur_time - press_time > self.hold_delay:
                if keys[pygame.K_a]:
                    figure_amount +=1
                    if figure_amount == self.figure_move_interval:
                        figure_amount = 0
                        cur_figure.move_x(pygame.K_a)
                elif keys[pygame.K_d]:
                    figure_amount +=1
                    if figure_amount == self.figure_move_interval:
                        figure_amount = 0
                        cur_figure.move_x(pygame.K_d)

            # Update figures positions and Render them all
            self.render_bricks()

            # Drawing field stripes
            self.draw_stripes()


class Menu:
    def __init__(self, game_state):
        # State and settings from GameStatus
        self.game_state = game_state

        # Main params
        self.clock = game_state.clock

    def menu_loop(self):
        while self.game_state.game_over:
            dt = self.clock.tick(60) / 1000.0
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.game_state.game_over = False
                        print(f'Game Over: {self.game_state.game_over}')
                        break

            self.game_state.screen.fill((0, 0, 0))

            print('Menu loop: working')

            pygame.display.update()