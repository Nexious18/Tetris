import pygame
import sys
from classes import Figure, O, I, T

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
        0: (30, 30, 30),
        1: (255, 0, 0),
        2: (138, 43, 226),
        3: (0, 255, 0),
        4: (0, 150, 255),
        5: (255, 165, 0),+
        6: (0, 255, 255),
        7: (255, 255, 0),
        8: (255, 20, 147),
        9: (50, 205, 50),
        10: (255, 255, 255),
    }

    for y in range(len(field)):
        for x in range(len(field[y])):
            if field[y][x] != 0:
                figure_rect = pygame.Rect(x*50, y*50, 50, 50)
                pygame.draw.rect(screen, colors[abs(field[y][x])], figure_rect)

#Checks if line must be deleted
def check_line(game_field):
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
figure = T(field)
figures = pygame.sprite.Group()
figures.add(figure)

running = True
while True:
    dt = clock.tick(60) / 1000.0
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)

    screen.fill((0, 0, 0))

    #Updating current figure
    if not figure.alive():
        update_field_elems(field)
        check_line(field)

        figure = Figure(field)
        figures.add(figure)

    figures.update(events)
    figures.draw(screen)

    #Update figures positions and Render them all
    render_bricks()

    #Drawing field stripes
    draw_stripes()

    pygame.display.update()