import pygame
import sys
from classes import Figure

#Field
field = [[0] * 10 for i in range(20)]

#Funcs
def draw_stripes():
    for y in range(0, 1001, 50):
        pygame.draw.line(screen, (255, 255, 255), (0, y), (1000, y), 1)

    for x in range(0, 501, 50):
        pygame.draw.line(screen, (255, 255, 255), (x, 0), (x, 1000), 1)

def render_bricks(window, bricks_list):
    if bricks_list:
        for brick in bricks_list:
            pygame.draw.rect(window, brick[1], brick[0])
    else:
        pass

pygame.init()

#Essential funcs
screen = pygame.display.set_mode((500, 1000))
clock = pygame.time.Clock()

#Tetris
bricks_list = []
figures = pygame.sprite.Group()
figures.add(Figure(field, bricks_list))

running = True
while True:
    dt = clock.tick(60) / 1000.0
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)

    screen.fill((0, 0, 0))

    #Updating current figure
    figures.update(events)
    figures.draw(screen)

    #Render all bricks
    render_bricks(screen, bricks_list)

    #Drawing field stripes
    draw_stripes()

    pygame.display.update()