import os

from settings import *
import pygame as pg
import pygame.freetype as ft
import sys


class App():
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode(WIN_SIZE)
        self.clock = pg.time.Clock()
        self.font = ft.SysFont(FONT_NAME, FONT_SIZE)
        self.dt = 0.0

    def update(self):
        pg.display.flip()
        self.dt = self.clock.tick() * 0.001

    def draw(self):
        self.screen.fill('black')
        self.drawFps()

    def drawFps(self):
        fps = f'{self.clock.get_fps() : .0f} FPS'
        self.font.render_to(self.screen, (0, 10), text=fps, fgcolor='green', bgcolor='black')

    def run(self):
        while True:
            self.checkEvents()
            self.update()
            self.draw()

    @staticmethod
    def checkEvents():
        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT:
                sys.exit(0)
        keyInput = pg.key.get_pressed()
        if keyInput is not None:
            if keyInput[pg.K_ESCAPE]:
                sys.exit(1)

    def loadImage(filename):
        if os.path.isfile(filename):
            return pg.image.load(filename).convert_alpha()
        else:
            raise Exception(f"Error loading image: {filename} – Check filename and path?")


if __name__ == "__main__":
    app = App()
    app.run()
