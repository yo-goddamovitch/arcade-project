import arcade
from pyglet.graphics import Batch

GRAVITY = 0.75
PLAYER_JUMP_SPEED = 10
WIDTH = 874
HEIGHT = 620


class Player(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/svivik.png")
        self.center_x = 250
        self.center_y = 300
        self.scale = 0.6
        self.jump_speed = PLAYER_JUMP_SPEED