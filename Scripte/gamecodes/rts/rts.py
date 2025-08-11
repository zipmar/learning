# -*- coding: UTF-8 -*-
import pygame
import sys
import Tilemap
import os

windowX = 1920
windowY = 1080

buildmenuX = windowX / 100 * 20
buildmenuY = 0
mapScreenX = windowX / 100 * 80
mapScreenY = windowY


def loadImage(filename):
    if os.path.isfile(filename):
        image = pygame.image.load(filename)
        image = image.convert_alpha()
        return image
    else:
        raise Exception(f"Error loading image: {filename} – Check filename and path?")


def main():
    pygame.init()
    clock = pygame.time.Clock()
    pygame.mouse.set_visible(True)

    screen = pygame.display.set_mode((windowX, windowY))
    build_menu_image = loadImage("data/images/menu.png").convert_alpha()
    screen.set_alpha(None)

    tile_map = Tilemap.Tilemap()

    map_screen = pygame.Surface((mapScreenX, mapScreenY))
    map_screen.fill((0, 0, 0))
    game_screen = pygame.Surface((mapScreenX, mapScreenY), pygame.HWSURFACE)

    camera_x = 0
    camera_y = windowY - mapScreenY

    while 1:
        # zeichnen ab hier

        screen.blit(build_menu_image, (windowX - buildmenuX, buildmenuY))

        for event in pygame.event.get():
            pygame.key.set_repeat(5, 5)

            if event.type == pygame.QUIT:
                sys.exit(0)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.event.post(pygame.event.Event(pygame.QUIT))

                if event.key == pygame.K_LEFT and camera_x < 0:
                    camera_x += 1
                if event.key == pygame.K_RIGHT:
                    camera_x -= 1

                # Und das gleiche nochmal für die y-Position.
                if event.key == pygame.K_UP and camera_y < 0:
                    camera_y += 1
                if event.key == pygame.K_DOWN:
                    camera_y -= 1

                if event.key == pygame.key.get_pressed()[pygame.K_UP] and camera_y < 0:
                    camera_y += 1
                if event.key == pygame.K_DOWN:
                    camera_y -= 1

                tile_map.handle_input(event.key)
        map_screen.fill((100, 20, 30))
        tile_map.render(map_screen)
        scale_map_screen = pygame.transform.scale(map_screen, (windowX * 2, windowY * 2))
        # print(scale_map_screen.get_height())
        game_screen.blit(scale_map_screen, (camera_x, camera_y))
        print(windowY - mapScreenY)
        screen.blit(game_screen, (0, windowY - mapScreenY))

        clock.tick(60)
        # print(pygame.mouse.get_pos())
        # print(pygame.mouse.get_pos()[0])
        # print(pygame.mouse.get_pos()[1])

        pygame.display.update()
        print(clock.get_fps())


if __name__ == '__main__':
    main()
