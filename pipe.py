import arcade
from pyglet.graphics import Batch

WIDTH = 874
HEIGHT = 620


class Pipe(arcade.Sprite):
    def __init__(self, gap, upper=True):
        super().__init__()
        self.texture = arcade.load_texture("images/digaben.png")
        self.center_x = WIDTH + 100
        self.center_y = 0 + gap
        self.scale = 0.4
        self.speed = -200
        if not upper:
            self.texture.flip_vertically()
            
    def update(self, delta_time):
        self.center_x += self.speed * delta_time