# Snake Game (Pygame Edition) 🐍

Klasyczna implementacja gry "Wąż" napisana w języku Python. Projekt skupia się na wykorzystaniu paradygmatu programowania obiektowego (OOP) do zarządzania stanem gry, kolizjami i renderowaniem grafiki.

## 🛠 Technologie
* **Język:** Python 3.x
* **Biblioteka:** Pygame
* **Struktura:** OOP (Klasy, Dziedziczenie po `pygame.sprite.Sprite`)

## 🌟 Główne funkcjonalności
* **Modułowa architektura:** Kod podzielony na logiczne pliki klas (`Waz`, `Segment`, `Jablko`, `Kierunek`).
* **Dynamiczne tło:** Proceduralne generowanie tekstury tła przy każdym uruchomieniu z wykorzystaniem losowych masek kolorów (`BLEND_ADD`).
* **System sterowania:** Obsługa ruchu w czterech kierunkach z zabezpieczeniem przed wykonaniem niedozwolonego zwrotu (np. w tył).
* **Mechanika ogona:** Dynamiczne dodawanie segmentów węża po zjedzeniu obiektu.

## 💡 Wyzwania i rozwiązania
Wyzwanie stanowiła synchronizacja ruchu głowy z resztą segmentów ciała. 
* **Rozwiązanie:** Zastosowałem mechanizm "śledzenia ostatniej pozycji". Każdy segment przesuwa się w miejsce, które w poprzedniej klatce zajmował segment go poprzedzający (lub głowa). Użycie `copy.deepcopy` pozwoliło uniknąć problemów z referencjami do obiektów `Rect` w Pythonie.
* **Timing:** Oddzieliłem pętlę renderowania (FPS) od logiki gry, wykorzystując `pygame.USEREVENT` timer, co zapewnia stałą prędkość węża niezależnie od wydajności komputera.

## 💻 Uruchomienie projektu

1. Upewnij się, że masz zainstalowanego Pythona.
2. Zainstaluj bibliotekę Pygame:
```bash
pip install pygame
