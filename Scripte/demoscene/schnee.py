import pygame
import random

BLUE = (0, 0, 255)
ORANGE = (255, 140, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

FENSTERBREITE = 640
FENSTERHOEHE = 480


def schnee_rieseln(screen, koordinaten):
    for i in range(1, 700):
        if koordinaten[i][1] > FENSTERHOEHE:
            koordinaten[i][1] = 0
            koordinaten[i][0] = random.randint(FENSTERBREITE / 2, FENSTERBREITE)
        koordinaten[i][1] += 5
        pygame.draw.ellipse(screen, WHITE, [koordinaten[i][0], koordinaten[i][1], 3, 3])
    return koordinaten


def zeichne_punkte(screen, anzahl_punkte, koordinaten, punkte_zaehler):
    punkte_zaehler += 1
    koordinate_x = random.randint(50, 350)
    koordinate_y = random.randint(50, 350)
    koordinaten.append((koordinate_x, koordinate_y))
    print("Anzahl der Punkte: ", anzahl_punkte)
    for i in range(1, anzahl_punkte):
        pygame.draw.ellipse(screen, WHITE, [koordinaten[i][0], koordinaten[i][1], 3, 3])

    return koordinaten, punkte_zaehler


def baelle_bewegen(ballpos_x, ballpos_y, BALL_DURCHMESSER, bewegung_x, bewegung_y, screen, farbe):
    for j in range(1, 100):
        pygame.draw.ellipse(screen, farbe[j], [ballpos_x[j], ballpos_y[j], BALL_DURCHMESSER[j], BALL_DURCHMESSER[j]])

        ballpos_x[j] += bewegung_x[j]
        ballpos_y[j] += bewegung_y[j]

        if ballpos_y[j] > FENSTERHOEHE - BALL_DURCHMESSER[j] or ballpos_y[j] < 0:
            bewegung_y[j] = bewegung_y[j] * -1

        if ballpos_x[j] > FENSTERBREITE - BALL_DURCHMESSER[j] or ballpos_x[j] < 0:
            bewegung_x[j] = bewegung_x[j] * -1

    return (ballpos_x, ballpos_y, bewegung_x, bewegung_y)


def main():
    pygame.init()
    screen = pygame.display.set_mode((FENSTERBREITE, FENSTERHOEHE))
    pygame.display.set_caption("Pygame-Spiel")
    spielaktiv = True
    clock = pygame.time.Clock()

    farbenliste = [BLUE, ORANGE, RED, GREEN, YELLOW]

    ballpos_x = [""]
    ballpos_y = [""]
    BALL_DURCHMESSER = [""]
    bewegung_x = [""]
    bewegung_y = [""]
    farbe = [""]

    # Listen befüllen, Startbedingungen für die Baelle
    for i in range(1, 100):
        BALL_DURCHMESSER.append(random.randint(10, 30))
        ballpos_x.append(random.randint(1, FENSTERBREITE - BALL_DURCHMESSER[i]))
        ballpos_y.append(random.randint(1, FENSTERHOEHE - BALL_DURCHMESSER[i]))
        # damit ein Ball nicht auf der Stelle liegen bleibt
        while True:
            bewegung_x_zufallszahl = random.randint(-3, 3)
            bewegung_y_zufallszahl = random.randint(-3, 3)
            if bewegung_x_zufallszahl != 0 or bewegung_y_zufallszahl != 0:
                break
        bewegung_x.append(bewegung_x_zufallszahl)
        bewegung_y.append(bewegung_y_zufallszahl)
        farbe.append(random.choice(farbenliste))

    punkte_zaehler = 0
    punkte_koordinaten = [("", "")]

    schneeflocke_koordinaten = [["", ""]]
    for k in range(1, 700):
        schneeflocke_x = random.randint(FENSTERBREITE / 2, FENSTERBREITE)
        schneeflocke_y = random.randint(0, FENSTERHOEHE)
        schneeflocke_koordinaten.append([schneeflocke_x, schneeflocke_y])

    while spielaktiv:
        for event in pygame.event.get():
            print(event)
            if event.type == pygame.QUIT:
                spielaktiv = False

        screen.fill(BLACK)

        punkte_koordinaten, punkte_zaehler = zeichne_punkte(screen, punkte_zaehler, punkte_koordinaten, punkte_zaehler)

        ballpos_x, ballpos_y, bewegung_x, bewegung_y = \
            baelle_bewegen(ballpos_x, ballpos_y, BALL_DURCHMESSER, bewegung_x, bewegung_y, screen, farbe)

        schneeflocke_koordinaten = schnee_rieseln(screen, schneeflocke_koordinaten)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    quit()


if __name__ == "__main__":
    main()
