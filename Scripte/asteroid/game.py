import pygame
import sys

screen_width = 600
screen_height = 800

# Standards
screen = pygame.display.set_mode([screen_width, screen_height], pygame.DOUBLEBUF, display=0)
clock = pygame.time.Clock()


class Player:
    def __init__(self, x, y):
        self.xpos = x
        self.ypos = y
        self.player = pygame.Surface([40, 60])

        self.player.fill((255, 0, 0))
        self.rect = pygame.draw.rect(self.player, (0, 100, 0), [10, 10, 20, 30])
        self.position = screen.blit(self.player, [self.xpos, self.ypos])
        self.speed = 15


def handle_input(xpos, ypos):
    events = pygame.event.get()
    for event in events:
        keyinput = pygame.key.get_pressed()
        if event.type == pygame.QUIT:
            sys.exit(0)
        if keyinput[pygame.K_ESCAPE]:
            sys.exit(1)
    keyinput = pygame.key.get_pressed()
    if keyinput[pygame.K_RIGHT]:
        xpos += 5
    if keyinput[pygame.K_LEFT]:
        xpos -= 5
    return xpos, ypos


def draw(x, y):
    screen.fill((0, 0, 0))
    Player((x / 2), y)


def main():
    pygame.init()
    xpos = screen_width / 2
    ypos = 700

    while True:
        clock.tick(60)

        # input handling
        xpos, ypos = handle_input(xpos, ypos)

        draw(xpos, ypos)

        pygame.display.flip()  # screen aktualisieren
        # clock.tick(60)  # 00 fps


if __name__ == '__main__':
    main()
