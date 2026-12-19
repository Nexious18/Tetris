import pygame
import sys
from random import sample
from classes import Figure, I, O, T, S, Z, J, L

#Field
field = [[0] * 10 for i in range(20)]

#Funcs
def draw_stripes():
    for y in range(0, 1001, 50):
        pygame.draw.line(screen, (255, 255, 255), (0, y),   (1000, y), 1)

    for x in range(0, 501, 50):
        pygame.draw.line(screen, (255, 255, 255), (x, 0), (x, 1000), 1)


def render_bricks():
    colors = {
        1: (0, 240, 240),  # I
        2: (240, 240, 0),  # O
        3: (160, 0, 240),  # T
        4: (0, 240, 0),  # S
        5: (240, 0, 0),  # Z
        6: (0, 0, 240),  # J
        7: (240, 160, 0),  # L
    }

    for y in range(len(field)):
        for x in range(len(field[y])):
            if field[y][x] != 0:
                figure_rect = pygame.Rect(x*50, y*50, 50, 50)
                pygame.draw.rect(screen, colors[abs(field[y][x])], figure_rect)

#Checks if line must be deleted
def check_rows(game_field):
    full_rows = []

    for indx in range(len(game_field) -1, -1, -1):
        if all(i > 0 for i in game_field[indx]):
            full_rows.append(indx)

    for indx in sorted(full_rows, reverse=True):
        del game_field[indx]

    for _ in range(len(full_rows)):
        game_field.insert(0, [0]*10)


#Makes field's elems positive
def update_field_elems(game_field):
    for y in range(len(game_field)):
        for x in range(len(game_field[y])):
            game_field[y][x] = abs(game_field[y][x])


pygame.init()

#Essential funcs
screen = pygame.display.set_mode((500, 1000))
clock = pygame.time.Clock()

#Tetris
figures_lst = [I, O, T, S, Z, J, L]
sample_lst = sample(figures_lst, len(figures_lst))
lst_indx = 0

cur_figure = sample_lst[lst_indx](field)
figures_group = pygame.sprite.Group()
figures_group.add(cur_figure)

figure_amount = 0
figure_move_interval = 6

press_time = 0
cur_time = 0
hold_delay = 300

running = True
while True:
    dt = clock.tick(60) / 1000.0
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)

        if event.type == pygame.KEYDOWN:
            if cur_figure.alive():
                press_time = pygame.time.get_ticks()
                cur_figure.move_x(event.key)

    screen.fill((0, 0, 0))

    #Updating current figure
    if not cur_figure.alive():
        update_field_elems(field)
        check_rows(field)

        lst_indx += 1
        if lst_indx == len(sample_lst):
            lst_indx = 0
            sample_lst = sample(sample_lst, len(sample_lst))

            cur_figure = sample_lst[lst_indx](field)
            figures_group.add(cur_figure)

        else:
            cur_figure = sample_lst[lst_indx](field)
            figures_group.add(cur_figure)

    figures_group.update(events)

    keys = pygame.key.get_pressed()

    cur_time = pygame.time.get_ticks()

    if cur_time - press_time > hold_delay:
        if keys[pygame.K_a]:
            figure_amount +=1
            if figure_amount == figure_move_interval:
                figure_amount = 0
                cur_figure.move_x(pygame.K_a)
        elif keys[pygame.K_d]:
            figure_amount +=1
            if figure_amount == figure_move_interval:
                figure_amount = 0
                cur_figure.move_x(pygame.K_d)


    #Update figures positions and Render them all
    render_bricks()

    #Drawing field stripes
    draw_stripes()

    pygame.display.update()