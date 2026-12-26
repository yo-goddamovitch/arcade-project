import arcade
import random
from player import Player
from pipe import Pipe
from pause_view import PauseView
from pyglet.graphics import Batch

WIDTH = 874
HEIGHT = 620
PLAYER_JUMP_SPEED = 10
TITLE = "Floppy Svin"
GRAVITY = 0.75


class GameView(arcade.View):
    def __init__(self, gravity=GRAVITY):
        super().__init__()
        self.background = arcade.load_texture("images/backgrounds/svinik_bg.jpg")
        self.time_passed = 0
        self.score = 0
        self.player = None
        self.gravity = gravity
        self.default_gravity = gravity
        self.physics_engine = None
        self.lost = False
        self.started = False
        self.needs_setup = True
        
    def on_show_view(self):
        if self.needs_setup:
            self.setup()
            self.needs_setup = False

    def setup(self):
        self.batch = Batch()
        self.score_text = arcade.Text("Score: 0", self.width - 100, self.height - 50, arcade.color.ORANGE, 20,
                                          anchor_x="center",anchor_y="center", bold=True, batch=self.batch)
        self.wall_list = arcade.SpriteList()
        self.player_list = arcade.SpriteList()
        self.pipe_list = arcade.SpriteList()
        self.pipe_not_touched_list = arcade.SpriteList()
        self.player = Player()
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
        if key == arcade.key.ESCAPE:
            pause_view = PauseView(self)
            self.window.show_view(pause_view)