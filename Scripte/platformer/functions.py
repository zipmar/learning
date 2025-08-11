import pygame
import sys


def quit_prg():
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            sys.exit(0)
    keyinput = pygame.key.get_pressed()
    if keyinput is not None:
        if keyinput[pygame.K_ESCAPE]:
            sys.exit(1)


