"""
ein bischen spielen mit klassen.
"""

# liste von farben
farben = ['Blau', 'Grün', 'Gelb', 'Rot', 'Schwarz']


class Auto:
    # constructor
    def __init__(self, new_farbe, new_tueren=0):
        self.farbe: str = new_farbe
        self.tueren: int = new_tueren


if __name__ == '__main__':

    for farbe in range(len(farben)):  # range() funktion mit strings
        auto = Auto(farben[farbe])
        if auto.farbe != 'Rot':
            print(f"Die Farbe des Wagen is {auto.farbe}")
        else:
            print(f"Die Farbe des Wagen is Scheisse! ({auto.farbe})")
