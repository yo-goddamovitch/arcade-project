import arcade
import random
from pyglet.graphics import Batch

GRAVITY = 0.75
PLAYER_JUMP_SPEED = 10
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


class Player(arcade.Sprite):
    def __init__(self, jump_speed):
        super().__init__()
        self.texture = arcade.load_texture("images/svivik.png")
        self.center_x = 250
        self.center_y = 300
        self.scale = 0.6
        self.jump_speed = jump_speed


class MyGame(arcade.Window):
    def __init__(self, width, height, title, gravity):
        super().__init__(width, height, title)
        self.background = arcade.load_texture("images/backgrounds/svinik_bg.jpg")
        self.time_passed = 0
        self.score = 0
        self.player = None
        self.gravity = gravity
        self.default_gravity = gravity
        self.physics_engine = None
        self.lost = False
        self.started = False

    def setup(self):
        self.batch = Batch()
        self.score_text = arcade.Text("Score: 0", self.width - 100, self.height - 50, arcade.color.ORANGE, 20,
                                          anchor_x="center",anchor_y="center", bold=True, batch=self.batch)
        self.wall_list = arcade.SpriteList()
        self.player_list = arcade.SpriteList()
        self.pipe_list = arcade.SpriteList()
        self.pipe_not_touched_list = arcade.SpriteList()
        self.player = Player(PLAYER_JUMP_SPEED)
        self.player_list.append(self.player)
        self.started = False
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player,
            gravity_constant=0,   # гравитация выключена до старта
            walls=self.wall_list,
        )

    def spawn_pipe(self, delta_time):
        GAP_SIZE = 740
        MARGIN = 100
        gap_center_y = random.randint(-300 + GAP_SIZE // 2 + MARGIN, HEIGHT + 300 - GAP_SIZE // 2 - MARGIN)
        top_pipe_y = gap_center_y + GAP_SIZE // 2
        bottom_pipe_y = gap_center_y - GAP_SIZE // 2
        top_pipe = Pipe(top_pipe_y)
        bottom_pipe = Pipe(bottom_pipe_y, False)
        self.pipe_list.append(top_pipe)
        self.pipe_list.append(bottom_pipe)
        self.pipe_not_touched_list = self.pipe_list
        
    def game_over(self):
        arcade.unschedule(self.spawn_pipe)
        self.lost = True
        for pipe in self.pipe_list:
            pipe.speed = 0
        self.game_over_text = arcade.Text("GAME OVER", self.width // 2, self.height // 2, arcade.color.ORANGE, 20,
                                          anchor_x="center",anchor_y="center", bold=True, batch=self.batch)
        self.retry_text = arcade.Text("Press f", self.width // 2, self.height // 2 - 30, arcade.color.BLACK, 15,
                                      anchor_x="center",anchor_y="center", bold=False, batch=self.batch)
        self.player.jump_speed = 0
    
    def on_draw(self):
        self.clear()
        rect = arcade.rect.XYWH(self.width // 2, self.height // 2, self.width, self.height)
        arcade.draw_texture_rect(self.background, rect)
        self.wall_list.draw()
        self.player_list.draw()
        self.pipe_list.draw()
        self.batch.draw()

    def on_update(self, delta_time):
        self.time_passed += delta_time
        if self.time_passed - self.score * 2 > 2:
            self.score += 1
            self.score_text.text = f"Score: {self.score}"
        if self.started and not self.lost:
            if self.player.bottom < 0 or self.player.top > HEIGHT:
                self.game_over()
        for i in range(len(self.pipe_list) - 1, -1, -1):
            pipe = self.pipe_list[i]
            if pipe.right <= 0:
                self.pipe_list.remove(pipe)
        for i in range(len(self.pipe_not_touched_list) - 1, -1, -1):
            pipe = self.pipe_not_touched_list[i]
            if pipe.right <= 0:
                self.pipe_not_touched_list.remove(pipe)
        for pipe in self.pipe_not_touched_list:
            if arcade.check_for_collision(self.player, pipe):
                self.player.scale = (self.player.scale[0], self.player.scale[1] + 0.3)
                self.player.jump_speed /= 1.2
                self.pipe_not_touched_list.remove(pipe)
        self.pipe_list.update()
        self.physics_engine.update()

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.UP, arcade.key.W, arcade.key.SPACE):
            if not self.started and not self.lost:
                self.started = True
                arcade.schedule(self.spawn_pipe, 2)
                self.physics_engine.gravity_constant = self.gravity
            self.player.change_y = self.player.jump_speed
        if key is arcade.key.F and self.lost:
            self.lost = False
            self.gravity = self.default_gravity
            print(self.gravity)
            self.setup()


def setup_game(width=WIDTH, height=HEIGHT, title="Floppy Svinik", gravity=GRAVITY):
    game = MyGame(width, height, title, gravity)
    game.setup()
    return game


def main():
    setup_game()
    arcade.run()


if __name__ == "__main__":
    main()