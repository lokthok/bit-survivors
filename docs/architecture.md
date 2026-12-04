# Architektur

## Projektstruktur

```
main.py                 Einstiegspunkt, ruft run_game() auf
game/
  settings.py           Grundwerte: Fenster, Geschwindigkeiten, Radien, Farben, Zeiten
  game_loop.py          Initialisierung, Sprite-Groups, Spielschleife
  core/
    circleshape.py      CircleShape: Position, Geschwindigkeit, Radius (Basis für Spieler und Bullet)
    shapes.py           Formen ohne Position: Circle, Rectangle, Hexagon, je mit collides_with()
    camera.py           Camera: folgt dem Spieler, liefert den Offset fürs Zeichnen
  entities/
    player.py
    enemies/
      enemy.py          Enemy: Position, Form, Lebenspunkte, take_damage(), die()
      bit.py            Bit
  maps/
    map.py              Spielfeld mit festen Grenzen
    grid.py             Hintergrundraster aus Zeichen
  weapons/
    weapon.py           Weapon: Abklingzeit, Reichweite, Zielwahl
    bullet.py           Bullet: verfolgt sein Ziel
  systems/
    spawner.py          erzeugt Gegner außerhalb des Bildschirms
    separation.py       schiebt überlappende Gegner auseinander
assets/                 Schriften, Grafiken, Sounds
```

Alle Imports sind absolut und gehen vom Projektordner aus (`from game.core.shapes import Rectangle`). Gestartet wird mit `uv run main.py` aus dem Projektordner.

## Spielschleife

Pro Frame:

1. Events verarbeiten
2. `updatable.update(dt)`: Bewegung und Logik aller Objekte, Waffen werden vom Besitzer aufgerufen
3. `separate()` für Gegner
4. Kamera folgt dem Spieler, Offset berechnen
5. Zeichnen
6. Trefferprüfung
7. Bild anzeigen, `dt` aus `clock.tick()`

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`.

## Sprite-Groups

Jede Klasse hat ein Klassenattribut `containers`. Neue Exemplare tragen sich darüber automatisch in ihre Groups ein. Unterklassen erben es. `kill()` entfernt ein Objekt aus allen Groups.

- `updatable`: alles mit `update(dt)`
- `drawable`: alles mit `draw(screen, offset)`, als `LayeredUpdates` (Ebene über `_layer`)
- `enemies`: Gegner
- `bullets`: Projektile

## Koordinaten und Darstellung

- Spiellogik rechnet in Weltkoordinaten, nur `draw()` rechnet mit dem Kamera-Offset in Bildschirmkoordinaten.
- Gezeichnet wird bei gerundeter Position plus ganzzahligem Offset, damit nichts gegeneinander zittert.
- Der Spieler wird geglättet gezeichnet (Supersampling), alles andere pixelgenau.
- Der Spieler ist ein Sechseck, seine Hitbox ist der Inkreis.

## Kampfsystem

### Data-Driven Design

Komposition und Konfiguration statt tiefer Vererbung.

- Es gibt eine Klasse `Enemy`. Gegnertypen sind Einträge in einem Dictionary `ENEMY_DEFINITIONS`; der Schlüssel ist der Name des Typs. `Enemy` liest den Eintrag und baut sich daraus zusammen.
- Code braucht nur, was Verhalten hat:
  - Form: Objekt aus `shapes.py`
  - KI (`ai_type`): eine Klasse pro Verhaltensart, z. B. Verfolger, Abstandhalter
  - Waffen: Objekte, im Eintrag beim Namen genannt
- Alles andere sind Werte.
- Waffen folgen demselben Muster (`WEAPON_DEFINITIONS`). Ein Angriff ist dadurch nicht an einen Träger gebunden: Spieler und Gegner tragen dieselben Waffen.

Beispiel für den Aufbau eines Eintrags (Werte sind Platzhalter):

```python
ENEMY_DEFINITIONS = {
    "bit": {
        "max_health": ...,
        "speed": ...,
        "shape": "rectangle",
        "size": ...,
        "tags": {"enemy", "grounded", "melee"},
        "target_tags": {"player"},
        "ai_type": "chaser",
        "weapons": ["wave"],
    },
}
```

### Tags

Jedes Objekt, das treffen oder getroffen werden kann (Spieler, Gegner, Projektil, Bodeneffekt), hat drei Mengen von Strings:

- `tags`: was das Objekt ist, z. B. `{"enemy", "grounded"}`
- `target_tags`: was es treffen darf, z. B. `{"player"}`
- `immunities`: wogegen es immun ist, z. B. `{"knockback"}`

Ein Angriffs-Objekt übernimmt `target_tags` von seinem Besitzer.

Ein Angriff darf ein Ziel treffen, wenn:

1. Angreifer und Ziel nicht dasselbe Objekt sind,
2. die Schnittmenge aus `target_tags` des Angreifers und `tags` des Ziels nicht leer ist,
3. das Ziel gegen keine Angriffsart des Angreifers immun ist.

Grundvokabular:

- Fraktionen: `player`, `enemy`, `hazard`, `destructible`
- Ebenen: `grounded`, `flying`
- Kampfart: `melee`, `ranged`

Zustände ändern Tags zur Laufzeit. Beispiel Verwirrung: Der Gegner bekommt `"enemy"` zusätzlich in seine `target_tags`.

### Trefferablauf

Erkennen, Regel und Wirkung sind getrennt:

1. **Erkennen (zentral):** Eine Stelle prüft jeden Frame die Angriffs-Objekte gegen mögliche Ziele (Kreis gegen Form) und danach die Tag-Regel.
2. **Regel (Angriffs-Objekt):** Das Angriffs-Objekt bekommt den Treffer gemeldet und entscheidet selbst, was folgt: verschwinden, weiterfliegen, sich das Ziel merken. Angriffe mit Lebensdauer (z. B. Welle) treffen jedes Ziel höchstens einmal und halten dafür eine Menge der getroffenen Ziele.
3. **Wirkung (Ziel):** Das Ziel wendet den Schaden in `take_damage(amount, source)` an. Unverwundbarkeit, Schild und später Resistenzen liegen beim Ziel.

Tod nur über `die()`, nie über `kill()` von außen.
