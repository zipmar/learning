import pygame.freetype as ft

FONT_SIZE = 14
FONT_NAME = 'Verdana'


def draw_fps(clock, screen):
    font = ft.SysFont(FONT_NAME, FONT_SIZE)
    fps = f'{clock.get_fps() : .0f} FPS'
    font.render_to(screen, (0, 10), text=fps, fgcolor='green', bgcolor='black')
