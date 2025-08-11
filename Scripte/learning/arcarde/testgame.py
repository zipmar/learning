"""

 -> Starting Template for arcarde library.

"""
import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Starting Template"
PLAYER_MOVEMENT_SPEED = 5

class Player:
    pass



class MyGame(arcade.Window):
    """
    Main application class.

    NOTE: Go ahead and delete the methods you don't need.
    If you do need a method, delete the 'pass' and replace it
    with your own code. Don't leave 'pass' in this program.
    """

    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)

        self.scene = None
        self.player_sprite = None
        self.dt = 0.0
        self.text = arcade.Text(text='text', start_x=50, start_y=50 - 14,
                                font_size=40, color=arcade.color.GREEN, bold=True)

        arcade.set_background_color(arcade.color.CORNFLOWER_BLUE)

        self.position_X = 400
        self.position_Y = 50

        # If you have sprite lists, you should create them here,
        # and set them to None

    def setup(self):
        """ Set up the game variables. Call to re-start the game. """
        # Create your sprites and sprite lists here

        self.scene = arcade.Scene()

    def on_draw(self):
        """
        Render the screen.
        """
        arcade.start_render()
        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.

        # Call draw() on all your sprite lists below
        # self.scene.draw()

        arcade.draw_point(self.position_X, self.position_Y, arcade.color.RED, 10)
        print(self.position_Y)
        # self.draw_fps()

        arcade.finish_render()

    def on_update(self, delta_time):
        """
        All the logic to move, and the game logic goes here.
        Normally, you'll call update() on the sprite lists that
        need it.
        """
        pass

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed."""

        if key == arcade.key.UP or key == arcade.key.W:
            self.position_Y = self.position_Y + PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.DOWN or key == arcade.key.S:
            self.position_Y = self.position_Y - PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.position_X = self.position_X - PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.position_X = self.position_X + PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.ESCAPE:
            arcade.exit()

    def on_key_release(self, key, modifiers):
        """Called when the user releases a key."""

        if key == arcade.key.UP or key == arcade.key.W:
            self.position_Y = self.position_Y + PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.DOWN or key == arcade.key.S:
            self.position_Y = self.position_Y - PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.position_X = self.position_X - PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.position_X = self.position_X + PLAYER_MOVEMENT_SPEED


    def on_mouse_motion(self, x, y, delta_x, delta_y):
        """
        Called whenever the mouse moves.
        """
        pass

    def on_mouse_press(self, x, y, button, key_modifiers):
        """
        Called when the user presses a mouse button.
        """
        pass

    def on_mouse_release(self, x, y, button, key_modifiers):
        """
        Called when a user releases a mouse button.
        """
        pass

    def draw_fps(self):
        self.text.text = f'{round(1 / 0.0166666666666, 1)} FPS'
        self.text.draw()


def main():
    """ Main function """
    game = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()
