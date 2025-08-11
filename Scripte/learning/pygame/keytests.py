import pygame
import sys

screen = pygame.display.set_mode((720, 480), display=1)


def up(up_state):
    if up:
        x = x + 1
        print(x)


def main():
    pygame.init()
    clock = pygame.time.Clock()
    x = 0

    while True:
        clock.tick(60)
        up_state = False
        print("while")

        for event in pygame.event.get():
            # Programm verlassen
            pygame.key.set_repeat(5,5)
            print(event)

            if event.type == pygame.QUIT:
                sys.exit(0)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    print("w")

            if event.type == pygame.KEYUP:
                print("q")

        screen.fill((0, 0, 0))
        pygame.display.update()


if __name__ == '__main__':
    main()
