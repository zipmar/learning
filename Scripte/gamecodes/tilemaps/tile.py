import pygame as pg
import os


class Tiletype:  # definieren der tile größe
    def __init__(self, name, start_x, start_y, width, height):
        self.name = name
        self.rect = pg.rect.Rect(start_x, start_y, width, height)


def load_image(filename, colorkey):     # image laDEN mit den tiles laden
    if os.path.isfile(filename):
        image = pg.image.load(filename)
        if image.get_alpha() is None:
            image = image.convert()
        else:
            image = image.convert_alpha()
        if colorkey is not None:
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey, pg.RLEACCEL)
        return image
    else:
        raise Exception(f"Error loading image: {filename} – Check filename and path?")


class Tileset:
    def __init__(self, image, colorkey, tile_width, tile_height):
        self.image = load_image(image, colorkey)
        self.tile_width = tile_width
        self.tile_height = tile_height
        self.tile_types = dict()

    def add_tile(self, name, start_x, start_y):
        self.tile_types[name] = Tiletype(name, start_x, start_y, self.tile_width, self.tile_height)

    def get_tile(self, name):
        try:
            return self.tile_types[name]
        except KeyError:
            return None
