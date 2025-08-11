import pygame


# Speichert die Daten eines Tile-Typs. Das eigentliche tile als Rechteck
class TileType:
    # definiert den einzelnen Tile für das dictonary.
    # name als key, start punkte für das rect
    def __init__(self, name, start_x, start_y, width, height):
        self.name = name
        self.rect = pygame.rect.Rect(start_x, start_y, width, height)


# laden des tile image
def load_image(image, colorkey):
    image = pygame.image.load(image)

    if image.get_alpha() is None:
        image = image.convert()
    else:
        image = image.convert_alpha()

    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pygame.RLEACCEL)

    return image


class TileSet:
    # leeres Dictionary für die Tile-Typen.
    # tile_width, tile_height ist die spätere Anzeige Größe
    def __init__(self, image, colorkey, tile_width, tile_height):
        self.image = load_image(image, colorkey)
        self.tile_width = tile_width
        self.tile_height = tile_height
        self.tile_types = dict()

    """
    dict() erstellen mit name
    start pos x und y
    definierte breite und höhe des tile
    """

    def add_tile(self, name, start_x, start_y):
        self.tile_types[name] = TileType(name, start_x, start_y, self.tile_width, self.tile_height)

    # Versuchen, einen Tile-Type über seinen Name in der Liste zu finden.
    # Falls der Name nicht existiert, geben wir None zurück.
    def get_tile(self, name):
        try:
            return self.tile_types[name]
        except KeyError:
            return None
