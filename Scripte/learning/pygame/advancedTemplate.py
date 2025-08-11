import os

from settings import *
import pygame as pg
import pygame.freetype as ft
import sys
from pygame._sdl2.video import Window, Renderer, Texture, Image


class Scene:
    def __init__(self):
        pg.init()
        self.window = Window(size=WIN_SIZE)
        self.renderer = Renderer(self.window)
        self.renderer.draw_color = (0, 0, 0, 255)
        self.clock = pg.time.Clock()
        self.dt = 0.0
        self.font = ft.SysFont('Verdana', FONT_SIZE)
        self.fps_size = [FONT_SIZE * 13, FONT_SIZE * 1.5]
        self.fps_surf = pg.Surface(self.fps_size)

    def update(self):
        self.dt = self.clock.tick(0) * 0.001

    def draw_fps(self, fps_on=True):
        if fps_on:
            self.fps_surf.fill('black')
            fps = f'{self.clock.get_fps() :.0f} FPS'
            self.font.render_to(self.fps_surf, (10, 10), text=fps, fgcolor='green', bgcolor='black')
            tex = Texture.from_surface(self.renderer, self.fps_surf)
            tex.draw((0, 0, *self.fps_size), (0, 0, *self.fps_size))

    def draw(self, image):
        self.renderer.clear()
        image.draw(None, None)
        if FPS:
            self.draw_fps()
        self.renderer.present()

    def loadingImage(self, filename):
        if os.path.isfile(filename):
            return pg.image.load(filename)
        else:
            raise Exception(f"Error loading image: {filename} – Check filename and path?")

    def check_events(self):
        for e in pg.event.get():
            if e.type == pg.QUIT or (e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE):
                pg.quit()
                sys.exit()

    def run(self):
        surface = pg.Surface((1920, 1080))
        surface.blit(self.loadingImage("assets/data/images/port.jpeg"), (0, 0))
        img = Texture.from_surface(self.renderer, surface)

        while True:
            self.check_events()
            self.update()
            self.draw(img)


if __name__ == '__main__':
    scene = Scene()
    scene.run()
