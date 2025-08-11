import pygame
import sys

FPS = 60
WITDH, HEIGHT = 800, 600
SURFACE = pygame.display.set_mode((WITDH, HEIGHT))


def quit_prg():
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)
    keyinput = pygame.key.get_pressed()
    if keyinput is not None:
        if keyinput[pygame.K_ESCAPE]:
            sys.exit(1)


def draw_surface():
    pygame.display.update()


def main():
    try:
        pygame.init()
        clock = pygame.time.Clock()
        pause = False
        while True:
            clock.tick(FPS)
            draw_surface()
            quit_prg()
    except KeyboardInterrupt:
        print('shutting down')


if __name__ == '__main__':
    main()
