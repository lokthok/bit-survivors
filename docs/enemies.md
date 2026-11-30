# Gegner

## Aktueller Stand

Einziger Gegnertyp ist `Asteroid` (`game/entities/enemies/asteroid.py`). Er fliegt geradeaus und teilt sich bei einem Treffer in zwei kleinere Asteroiden, bis ein Mindestradius erreicht ist. `AsteroidField` (`game/systems/spawner.py`) erzeugt in festen Abständen Asteroiden an einem zufälligen Bildschirmrand.

## Geplante Struktur

Eine Datei pro Gegnertyp im Paket `game/entities/enemies/`:

```
enemies/
  __init__.py      sammelt alle Gegnertypen
  base.py          Basisklasse Enemy
  <typ>.py         ein konkreter Gegner pro Datei
```

### Basisklasse `Enemy`

Erbt von `CircleShape` und enthält alles, was jeder Gegner hat:

- Lebenspunkte (`max_hp`, `hp`)
- Geschwindigkeit
- Kontaktschaden
- Ziel (der Spieler)
- `take_damage(amount)` und `die()`

Werte wie `max_hp` und `speed` sind Klassenattribute. Konkrete Gegner überschreiben nur, was bei ihnen anders ist, und ihre `draw()`-Methode.

`Enemy.containers` wird einmal in `game_loop.py` gesetzt; alle Unterklassen erben es.

### Gegnertypen in `__init__.py`

```python
from game.entities.enemies.base import Enemy
from game.entities.enemies.bat import Bat

ENEMY_TYPES: list[type[Enemy]] = [Bat]
```

Klassen sind in Python normale Objekte. Der Spawner kann deshalb zur Laufzeit eine Klasse aus einer Liste auswählen und aufrufen. Alle Gegnertypen werden einmal beim Start importiert; erzeugt werden Exemplare jederzeit während des Spiels.

## Verhalten

- **Nahkämpfer (Standard):** laufen direkt auf den Spieler zu, deutlich langsamer als die Asteroiden. Richtung pro Frame: `(ziel - position).normalize() * speed`.
- **Fernkämpfer:** halten Abstand zum Spieler, folgen nur, wenn die Distanz zu groß wird, und greifen aus der Ferne an. Zielverhalten: entweder direkt auf die aktuelle Position oder mit Vorhalten auf die voraussichtliche Position.

## Spawning und Wellen

Der Spawner hält eine Tabelle statt fest verdrahteter Klassen:

```python
# (ab Sekunde, Gegnertyp, Gewicht)
SPAWN_TABLE: list[tuple[float, type[Enemy], int]] = [
    (0, Bat, 5),
    (30, Skeleton, 2),
]
```

Aus allen Einträgen, deren Startzeit erreicht ist, wird gewichtet zufällig gewählt.

Geplant:

- Spawnrate und Gegnerstärke steigen mit der Spielzeit
- Feste Wellen zu bestimmten Zeitpunkten, mit Ankündigung
- Wellen, die durch Ereignisse ausgelöst werden: Item aufsammeln, bestimmten Bereich betreten

## Schaden und Treffer

- Jede Waffe verursacht Schaden über `take_damage()`.
- Getroffene Gegner blinken kurz auf.
- Bei Kollisionsprüfungen bricht die Schleife über Projektile ab, sobald ein Gegner tot ist (`if not enemy.alive(): break`). Sonst kann derselbe Gegner im selben Frame mehrfach sterben.
- Jeder getötete Gegner lässt ein XP-Item fallen.
