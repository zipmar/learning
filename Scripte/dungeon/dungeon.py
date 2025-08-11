# -*- coding: UTF-8 -*-
from util.debug import *
from util.settings import *
import pygame as pg
# import map
import sys
import tilemap


class Dungeon:
    def __init__(self):     # Constructor
        pg.init()  # pygame init
        pg.mouse.set_visible(True)  # mauszeiger anzeigen
        self.canvas = pg.display.set_mode(WindowSize.WIN_SIZE4.value)  # display größe setzen
        self.screen_x = 0  # startpunkt x
        self.screen_y = 0  # startpunkt y
        self.screen = pg.Surface((1980, 1600))  # surface größe setzen
        self.clock = pg.time.Clock()  # pygame clock holen
        self.dt = 0.0  # deltatime auf 0.0 setzen
        self.tile_map = tilemap.Tilemap()  # tilemap setzen

    def update(self):   # update des screens
        pg.display.update()  # display update , performanter als flip()?
        tick = self.clock.tick(FPS_SIZE)  # fps auf 60 setzen
        self.dt = tick * 0.002  # deltatime setzen

    def draw(self):
        self.canvas.fill('black')
        self.canvas.blit(self.screen, (self.screen_x, self.screen_y))
        draw_fps(self.clock, self.canvas)

    def run(self):
        self.screen.fill((40, 40, 40))
        self.tile_map.render(self.screen)

        while 1:
            for event in pg.event.get():
                pg.key.set_repeat(5, 5)

                if event.type == pg.QUIT:
                    sys.exit(0)

                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        pg.event.post(pg.event.Event(pg.QUIT))

                    if event.key == pg.K_LEFT:
                        self.screen_x -= 50 * self.dt
                        print(self.screen_x)

                    if event.key == pg.K_RIGHT:
                        self.screen_x += 50 * self.dt
                        print(self.screen_x)

                    if event.key == pg.K_UP:
                        self.screen_y -= 50 * self.dt
                        print("up")

                    if event.key == pg.K_DOWN:
                        self.screen_y += 50 * self.dt
                        print("down")

            self.update()
            self.draw()


if __name__ == "__main__":
    dungeon = Dungeon()
    dungeon.run()
