from pyray import *

init_window(800, 450, "Hello")
set_target_fps(60)
shape_pos = Vector2(0,400)

while not window_should_close():
    begin_drawing()
    clear_background(WHITE)
    draw_text("Hello world", 190, 200, 20, VIOLET)
    draw_rectangle_v(shape_pos, Vector2(30,30), MAGENTA)
    draw_fps(0,0)
    end_drawing()
close_window()