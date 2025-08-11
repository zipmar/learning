import pygame

# Standards
screen = pygame.display.set_mode((1200, 600), pygame.DOUBLEBUF, display=0)  # display = 1 nur zum test
clock = pygame.time.Clock()
image = pygame.image.load("data/back.png")
background = pygame.transform.scale(image, [1200, 600])


class Player:
    def __init__(self, x, y):
        self.xpos = x
        self.ypos = y
        self.player = pygame.Surface([40, 60])

        self.player.fill((255, 0, 0))
        self.rect = pygame.draw.rect(self.player, (255, 0, 0), [40, 60, 100, 100])
        self.position = screen.blit(self.player, [self.xpos, self.ypos])
        self.speed = 3


def draw(x, y):
    screen.blit(background, (0, 0))
    Player(x, y)


def main():
    pygame.init()

    xpos = 10
    ypos = 400

    while True:
        # hier mein code
        functions.quit_prg()  # prg beenden

        # screen.fill((0, 0, 0))  # hintergrund mit schwarz füllen
        #
        # zeichnen ab hier

        keyinput = pygame.key.get_pressed()
        if keyinput[pygame.K_UP]:
            ypos -= 3
        if keyinput[pygame.K_DOWN]:
            ypos += 3

        if keyinput[pygame.K_RIGHT]:
            xpos += 3

        if keyinput[pygame.K_LEFT]:
            xpos -= 3

        draw(xpos, ypos)

        pygame.display.flip()  # screen aktualisieren
        # clock.tick(60)  # 00 fps
        clock.tick(60)


if __name__ == '__main__':
    main()
