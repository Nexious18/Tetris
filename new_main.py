import pygame
from game_classes import GameStatus, Game, Menu

pygame.init()

game_status = GameStatus()
game = Game(game_status)
menu = Menu(game_status)

while True:
    if game_status.game_over:
        menu.menu_loop()
    else:
        game.game_loop()