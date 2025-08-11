"""
Test Script zum lernen von pygame und python.
Es werden Klassen und Funktionen verwendet,
sowie pygame events um das Programm sauber zu beenden.
Des weiteren wird mit den Grundlagen von pygame experimentiert.
"""

import pygame
import sys

FPS = 0
WITDH, HEIGHT = 800, 600
SURFACE = pygame.display.set_mode((WITDH, HEIGHT))


class Lines:
    def __init__(self, surface, x, y):
        self.surface = surface
        self.x = x
        self.y = y

    def printLine(self):
        pygame.draw.line(self.surface, (49, 150, 100), self.x, self.y)


# def draw_in_surface():
#     pygame.draw.line(SURFACE, (49, 150, 100), (130, 100), (160, 130))


# ordentliches programm beenden
def quit_prg():
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)
    keyinput = pygame.key.get_pressed()
    if keyinput is not None:
        if keyinput[pygame.K_ESCAPE]:
            sys.exit(1)


def main():
    XPOS = 400
    YPOS = 100
    right = False
    left = False

    try:
        pygame.init()
        clock = pygame.time.Clock()
        pause = False
        while True:
            clock.tick(FPS)
            # hier mein code
            quit_prg()

            SURFACE.fill((0, 0, 0))

            if XPOS <= 400 and right == False:
                XPOS = XPOS + 1
            else:
                right = True

            if XPOS >= 100 and right == True:
                XPOS = XPOS - 1
            else:
                right = False

            if YPOS <= 400 and left == False:
                YPOS = YPOS + 1
            else:
                left = True

            if YPOS >= 100 and left == True:
                YPOS = YPOS - 1
            else:
                left = False

            line = Lines(SURFACE, (XPOS, 100), (YPOS, 350))
            line.printLine()
            # draw_in_surface()
            pygame.display.flip()
            print(clock.get_fps())
    except KeyboardInterrupt:
        print('shutting down')


if __name__ == '__main__':
    main()
