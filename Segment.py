import pygame
import copy

# - klasa Segment, która dziedziczy po Sprite
# - konstruktor, wywołujący konstruktor klasy nadrzędnej
# - w konstruktorze utworzyć zmienną obraz i wczytać grafikę
# -  w konstruktorze utworzyć zmienną pozycja i ustawić współrzędne (-32, -32, 32, 32)

class Segment(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.obraz = pygame.image.load("img/segment.png")
        self.pozycja = pygame.Rect(-32, -32, 32, 32)
        self.ostatnia_pozycja = None

    def przesun(self, nowa_pozycja):
        self.ostatnia_pozycja = copy.deepcopy(self.pozycja)
        self.pozycja = copy.deepcopy(nowa_pozycja)