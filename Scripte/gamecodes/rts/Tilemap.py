# -*- coding: UTF-8 -*-

import pygame
import TileSet


# Die Tilemap Klasse verwaltet die Tile-Daten, die das Aussehen der Karte beschreiben.
class Tilemap:
    def __init__(self):
        # Wir erstellen ein neues Tileset.
        # Hier im Tutorial fügen wir manuell vier Tile-Typen hinzu.
        self.tileset = TileSet.TileSet('data/images/tmw_desert_spacing2.png', (255, 0, 255), 32, 32)

        self.tileset.add_tile("1", 0, 0)
        self.tileset.add_tile("2", 32, 32)
        self.tileset.add_tile("3", 64, 0)
        self.tileset.add_tile("4", 96, 0)
        self.tileset.add_tile("5", 128, 0)
        self.tileset.add_tile("6", 160, 0)
        self.tileset.add_tile("7", 192, 0)
        self.tileset.add_tile("8", 224, 0)

        # Festlegen der Startposition der Kamera. Hier (0, 0).
        self.camera_x = 0
        self.camera_y = 0

        # Die Größe der Maps in Tiles.
        self.width = 16
        self.height = 16

        # Manuelles Befüllen der Tile-Liste:

        self.map_data = [['1', '2', '3', '4', '5', '6', '7', '8', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '3', '4', '5', '6', '7', '8', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '3', '4', '5', '6', '7', '8', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '3', '4', '5', '6', '7', '8', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '2', '3', '4', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1'],
                         ['1', '3', '3', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1', '1']]

    # Tastendrücken verarbeiten um map zu verschieben:
    def handle_input(self, key):
        # Pfeiltaste links oder rechts erhöht bzw. verringert die x-Position der Kamera.
        if key == pygame.K_LEFT:
            self.camera_x += 1
        if key == pygame.K_RIGHT and self.camera_x >= 1:
            self.camera_x -= 1

        # Und das gleiche nochmal für die y-Position.
        if key == pygame.K_UP:
            self.camera_y += 1
        if key == pygame.K_DOWN:
            self.camera_y -= 1

    def render(self, screen):
        j = 1
        for ty in range(0, int(screen.get_height() / self.tileset.tile_height)):
            if ty >= self.height or ty < 0:
                continue
            # Die aktuelle Zeile zum einfacheren Zugriff speichern.
            line = self.map_data[ty]

            # Und jetzt spaltenweise die Tiles rendern.
            for tx in range(0, int(screen.get_width() / self.tileset.tile_width) + 1):
                # Auch hier müssen wir die Kamera beachten.
                if tx >= self.width or tx < 0:
                    continue
                # Wir versuchen, die Daten des Tiles zu bekommen.
                tilename = line[tx]
                tile = self.tileset.get_tile(tilename)
                # Falls das nicht fehlschlägt können wir das Tile auf die screen-Surface blitten.
                if tile is not None:
                    j += 1
                    screen.blit(self.tileset.image, (tx * self.tileset.tile_width, ty * self.tileset.tile_height),
                                tile.rect)
