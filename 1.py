import arcade
from arcade.gui import UIManager, UITextureButton
from arcade.gui.widgets.layout import UIAnchorLayout, UIBoxLayout

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Pink Worm And Others"
SPEED = 2


class Player(arcade.Sprite):
    def __init__(self, n):
        super().__init__()
        self.hero = n

        # Загрузка текстур для анимации ходьбы
        self.heros = [[arcade.load_texture(":resources:images/enemies/wormPink.png"), arcade.load_texture(":resources:images/enemies/slimePurple.png")], 
                      [arcade.load_texture(":resources:images/enemies/wormGreen.png"), arcade.load_texture(":resources:images/enemies/wormGreen_move.png")],
                      [arcade.load_texture(":resources:images/enemies/frog.png"), arcade.load_texture(":resources:images/enemies/frog_move.png")]]
        self.animation_timer = 0
        self.current_texture = 0
        self.texture = self.heros[self.hero][self.current_texture]

    def update(self, delta_time):
        # Обновление позиции
        self.center_x += self.change_x
        self.center_y += self.change_y

        # Анимация ходьбы
        self.animation_timer += 1
        if self.animation_timer >= 10:
            self.animation_timer = 0
            self.current_texture += 1
            self.current_texture %= 2
            self.texture = self.heros[self.hero][self.current_texture]


class MyGUIWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.GRAY)

        # UIManager — сердце GUI
        self.manager = UIManager()
        self.manager.enable()
        self.anchor_layout = UIAnchorLayout(y=self.height // 3)
        self.box_layout = UIBoxLayout(vertical=False, space_between=10)
        self.anchor_layout.add(self.box_layout)
        self.manager.add(self.anchor_layout)

        # Layout для организации — как полки в шкафу
        self.anchor_layout = ...
        ...

        # Добавим все виджеты в box, потом box в anchor
        self.setup_widgets()  # Функция ниже
        ...
        

    def setup_widgets(self):
        # Здесь добавим ВСЕ виджеты — по порядку!
        texture_normal = arcade.load_texture(":resources:/gui_basic_assets/button/red_normal.png")
        texture_hovered = arcade.load_texture(":resources:/gui_basic_assets/button/red_hover.png")
        texture_pressed = arcade.load_texture(":resources:/gui_basic_assets/button/red_press.png")
        texture_button = UITextureButton(text="Pink Worm", texture=texture_normal,
                                        texture_hovered=texture_hovered,
                                        texture_pressed=texture_pressed,
                                        scale=1.0) 
        texture_button1 = UITextureButton(text="Green Worm", texture=texture_normal,
                                        texture_hovered=texture_hovered,
                                        texture_pressed=texture_pressed,
                                        scale=1.0) 
        texture_button2 = UITextureButton(text="Frog", texture=texture_normal,
                                        texture_hovered=texture_hovered,
                                        texture_pressed=texture_pressed,
                                        scale=1.0) 
        texture_button.on_click = self.change_hero
        self.box_layout.add(texture_button)
        texture_button1.on_click = self.change_hero1
        self.box_layout.add(texture_button1)
        texture_button2.on_click = self.change_hero2
        self.box_layout.add(texture_button2)

    def setup(self):
        self.player = Player(0)
        self.player.center_x = SCREEN_WIDTH // 2
        self.player.center_y = SCREEN_HEIGHT // 2
        self.all_sprites = arcade.SpriteList()
        self.all_sprites.append(self.player)

    def change_hero(self, event):
        self.player.hero = 0

    def change_hero1(self, event):
        self.player.hero = 1

    def change_hero2(self, event):
        self.player.hero = 2

    def on_draw(self):
        self.clear()
        self.all_sprites.draw()
        self.manager.draw()

    def on_update(self, delta_time: float) -> bool | None:
        self.all_sprites.update()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP:
            self.player.change_y = SPEED
        elif key == arcade.key.DOWN:
            self.player.change_y = -SPEED
        elif key == arcade.key.RIGHT:
            self.player.change_x = SPEED
        elif key == arcade.key.LEFT:
            self.player.change_x = -SPEED

    def on_key_release(self, key, modifiers):
        if key == arcade.key.UP:
            self.player.change_y = 0
        elif key == arcade.key.DOWN:
            self.player.change_y = 0
        elif key == arcade.key.RIGHT:
            self.player.change_x = 0
        elif key == arcade.key.LEFT:
            self.player.change_x = 0


def setup_game(width=800, height=600, title="Pink Worm And Others"):
    game = MyGUIWindow(width, height, title)
    game.setup()
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
    