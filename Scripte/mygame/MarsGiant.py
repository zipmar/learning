import os
import sys
import pygame

from assets.settings import *
from assets.debug import *
import pygame.freetype as ft


class Scene():
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(WIN_SIZE)
        self.clock = pygame.time.Clock()
        self.font = ft.SysFont(FONT_NAME, FONT_SIZE)
        self.dt = 0.0

    def update(self):
        pygame.display.flip()
        self.dt = self.clock.tick() * 0.001

    def draw(self):
        self.screen.fill('black')
        self.draw_fps()

    def draw_fps(self, on=True):
        if on == True:
            fps = f'{self.clock.get_fps() : .0f} FPS'
            self.font.render_to(self.screen, (0, 10), text=fps, fgcolor='green', bgcolor='black')

    def run(self):
        while True:
            self.checkEvents()
            self.update()
            self.draw()

    def checkEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit(0)
        keyInput = pygame.key.get_pressed()
        if keyInput is not None:
            if keyInput[pygame.K_ESCAPE]:
                sys.exit(1)

    def loadImage(filename):
        if os.path.isfile(filename):
            return pygame.image.load(filename).convert_alpha()
        else:
            raise Exception(f"Error loading image: {filename} – Check filename and path?")


if __name__ == "__main__":
    scene = Scene()
    scene.run()
