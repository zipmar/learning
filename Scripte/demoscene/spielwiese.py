import pygame
import sys

screen = pygame.display.set_mode((1600, 1080))

surface = pygame.Surface([300, 300], pygame.SRCALPHA)
surface.fill((0, 0, 255))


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


def rotieren(x, y, bild, gradangabe):
    rotiert = pygame.transform.rotate(bild, gradangabe)
    groesse = rotiert.get_rect(center=(600,500))
    screen.blit(rotiert, groesse)
    # screen.blit(rotiert, (x - groesse.center[0], y - groesse.center[1]))


def main():
    gradzahl = 0
    try:
        pygame.init()
        clock = pygame.time.Clock()
        pause = False
        while True:
            clock.tick(0)
            # hier mein code
            quit_prg()

            screen.fill((0, 0, 0))

            if gradzahl <= 359:
                gradzahl += 1
            else:
                gradzahl = 0

            rotieren(600, 300, surface, gradzahl)

            # draw_in_surface()
            pygame.display.flip()
            print(clock.get_fps())

    except KeyboardInterrupt:
        print('shutting down')


if __name__ == '__main__':
    main()
