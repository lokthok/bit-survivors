# Architektur

## Projektstruktur

```
main.py                 Einstiegspunkt, ruft run_game() auf
game/
  settings.py           Konstanten: Fenstergröße, Geschwindigkeiten, Radien, Raten
  game_loop.py          Initialisierung, Sprite-Groups, Spielschleife
  core/                 Basisklassen ohne Spielinhalt
    circleshape.py      CircleShape: Position, Geschwindigkeit, Radius, Kreis-Kollision
  entities/             Objekte mit Position in der Welt
    player.py
    enemies/
      asteroid.py
  weapons/              Waffen und Projektile
    shot.py
  systems/              Logik, die viele Objekte steuert
    spawner.py          Erzeugt in festen Abständen Gegner am Rand
assets/                 Grafiken und Sounds
```

Ordner sind nach ihrer Rolle im Spiel sortiert, nicht nach Dateityp. Unterordner entstehen erst, wenn es mehrere Dateien derselben Art gibt.

## Imports

Alle Imports sind absolut und gehen vom Projektordner aus:

```python
from game.core.circleshape import CircleShape
from game import settings as s
```

Das Spiel wird deshalb immer vom Projektordner aus gestartet (`uv run main.py`).

Jeder Ordner mit Python-Code enthält eine `__init__.py`. `game/__init__.py` bleibt leer, damit beim Import von `game.settings` keine zirkulären Imports entstehen. Paketeigene `__init__.py`-Dateien in tieferen Ebenen (z. B. `enemies/`) dürfen ihre eigenen Module re-exportieren oder Typlisten bereitstellen.

## Spielschleife

`run_game()` initialisiert Pygame, legt Fenster, Uhr und Sprite-Groups an und startet `game_loop()`. Jeder Durchlauf der Schleife:

1. Events verarbeiten (Fenster schließen)
2. `updatable.update(dt)`: alle Objekte bewegen sich und führen ihre Logik aus
3. Bildschirm leeren und alle Objekte aus `drawable` zeichnen
4. Kollisionen prüfen
5. Bild anzeigen, `dt` aus `clock.tick(60)` berechnen

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`, damit die Spielgeschwindigkeit nicht von der Framerate abhängt.

## Sprite-Groups und `containers`

| Group | Inhalt | Zweck |
|---|---|---|
| `updatable` | alles mit Logik | einmal pro Frame `update(dt)` |
| `drawable` | alles Sichtbare | einmal pro Frame `draw(screen)` |
| `asteroids` | Gegner | Kollisionsprüfung |
| `shots` | Projektile | Kollisionsprüfung |

Jede Klasse bekommt ein Klassenattribut `containers` mit den Groups, in die neue Exemplare automatisch eingetragen werden:

```python
Asteroid.containers = (asteroids, updatable, drawable)
```

`CircleShape.__init__` übergibt `containers` an `pygame.sprite.Sprite.__init__`. Unterklassen erben `containers`: Wird es auf einer Basisklasse wie `Enemy` gesetzt, landen alle Gegnertypen automatisch in den richtigen Groups, ohne dass `game_loop.py` die einzelnen Typen kennen muss.

`kill()` entfernt ein Objekt aus allen Groups.

## Koordinatensysteme (geplant)

Das Spielfeld wird größer als das Fenster, und die Kamera folgt dem Spieler. Dafür gibt es zwei Koordinatensysteme:

- **Weltkoordinaten:** Position eines Objekts auf dem Spielfeld. Alle Spiellogik (Bewegung, Kollision, Reichweite, Zielsuche) rechnet ausschließlich hier.
- **Bildschirmkoordinaten:** Position auf dem Fenster. Nur das Zeichnen rechnet hier.

Umrechnung über einen Kamera-Offset:

```
bildschirm = welt - kamera_position + fenstermitte
```

Die Kamera-Position ist die Position des Spielers. Objekte bekommen beim Zeichnen den Offset übergeben, statt selbst die Kamera zu kennen.

## Trennung von Logik und Darstellung

Spiellogik arbeitet auf einer flachen 2D-Ebene. Nur `draw()` entscheidet, wie ein Objekt aussieht. Dadurch lässt sich die Optik später austauschen (z. B. pseudo-isometrische geometrische Formen oder eine Portierung nach OpenGL), ohne die Spiellogik anzufassen.
