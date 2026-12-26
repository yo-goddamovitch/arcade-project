import arcade
import random
from game_view import GameView
from menu_view import MenuView
from pyglet.graphics import Batch

GRAVITY = 0.75
PLAYER_JUMP_SPEED = 10
WIDTH = 874
HEIGHT = 620


# def setup_game(width=WIDTH, height=HEIGHT, title="Floppy Svinik", gravity=GRAVITY):
#     game = MyGame(width, height, title, gravity)
#     game.setup()
#     return game


# def main():
#     setup_game()
#     arcade.run()


# if __name__ == "__main__":
#     main()

window = arcade.Window(WIDTH, HEIGHT, "Учимся ставить на паузу")
menu_view = MenuView()
window.show_view(menu_view)
arcade.run()