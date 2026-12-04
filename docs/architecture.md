# Architektur

## Projektstruktur

```
main.py                 Einstiegspunkt, ruft run_game() auf
game/
  settings.py           allgemeine Grundwerte: Fenster, Spieler, Farben, Zeiten
  game_loop.py          Initialisierung, Sprite-Groups, Spielschleife
  data/                 nur Definitionen (Dictionaries), keine Logik
    enemies.py          ENEMY_DEFINITIONS
  objects/              alles, wovon es Instanzen im Spiel gibt
    game_object.py      GameObject: Basisklasse mit Anmeldung in den Groups, Position, Form, Kollision
    player.py           Player
    enemy.py            Enemy: baut sich aus einem Eintrag in ENEMY_DEFINITIONS
    weapon.py           Weapon: Abklingzeit, Reichweite, Zielwahl
    bullet.py           Bullet: verfolgt sein Ziel
    map.py              Spielfeld mit festen Grenzen
  systems/              Werkzeuge und Logik über viele Objekte
    shapes.py           Formen ohne Position, collide() für jede Form gegen jede Form
    camera.py           Camera: folgt dem Spieler, liefert den Offset fürs Zeichnen
    grid.py             Hintergrundraster aus Zeichen
    spawner.py          erzeugt Gegner außerhalb des Bildschirms
    separation.py       schiebt überlappende Gegner auseinander
assets/                 Schriften, Grafiken, Sounds
```

Drei Ordner, ohne Unterordner: `data/` enthält nur Definitionen für Inhalte (Gegner, Waffen, später Maps). `objects/` enthält alles, wovon es Instanzen im Spiel gibt. `systems/` enthält alles andere. Neue Gegner und Waffen sind Einträge in `data/`, keine neuen Klassen. `settings.py` enthält nur allgemeine Grundwerte.

Alle Imports sind absolut und gehen vom Projektordner aus (`from game.systems.shapes import Rectangle`). Gestartet wird mit `uv run main.py` aus dem Projektordner.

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
- Der Spieler ist ein Sechseck, seine Hitbox ist der Inkreis. Er ist das einzige Objekt, das sich dreht.

## Formen und Kollision

- Formen: Kreis, Rechteck, Dreieck, Fünfeck, Sechseck. Dreieck, Fünfeck und Sechseck sind regelmäßig, ihre Größe ist der Abstand vom Mittelpunkt zu den Ecken. Dreieck und Fünfeck zeigen mit einer Ecke nach oben, das Sechseck mit Ecken nach links und rechts (oben und unten flach), das Rechteck steht achsenparallel.
- Die Form ist die Hitbox. Es gibt keine getrennten Hit-, Hurt- oder Pushboxen: Treffer, Wegschieben unter Gegnern und Spieler gegen Gegner benutzen dieselbe Prüfung.
- Formen drehen sich nicht. Ausnahme ist der Spieler, dessen Hitbox ein Kreis ist und deshalb von der Drehung nicht abhängt.
- `collide()` prüft jede Form gegen jede Form. Zuerst werden die Umkreise verglichen, nur bei Überlappung folgt der genaue Test nach dem Separating Axis Theorem. Das Ergebnis ist `None` oder der kürzeste Vektor, der das zweite Objekt aus dem ersten schiebt.
- `GameObject.collides_with(other)` fragt nur, ob sie sich berühren, `GameObject.get_push(other)` liefert den Schiebevektor.

## Kampfsystem

### Data-Driven Design

Komposition und Konfiguration statt tiefer Vererbung.

- Es gibt eine Klasse `Enemy`. Gegnertypen sind Einträge in einem Dictionary `ENEMY_DEFINITIONS` in `game/data/enemies.py`; der Schlüssel ist der Name des Typs. `Enemy` liest den Eintrag und baut sich daraus zusammen.
- Code braucht nur, was Verhalten hat:
  - Form: Objekt aus `shapes.py`. Der Eintrag nennt die aktive Form in `"shape"` und hat unter `"shapes"` einen eigenen Wertesatz für jede Form.
  - KI (`ai_type`): eine Klasse pro Verhaltensart, z. B. Verfolger, Abstandhalter
  - Waffen: Objekte, im Eintrag beim Namen genannt
- Alles andere sind Werte.
- Waffen folgen demselben Muster (`WEAPON_DEFINITIONS` in `game/data/weapons.py`). Ein Angriff ist dadurch nicht an einen Träger gebunden: Spieler und Gegner tragen dieselben Waffen.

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

1. **Erkennen (zentral):** Eine Stelle prüft jeden Frame die Angriffs-Objekte gegen mögliche Ziele (Form gegen Form) und danach die Tag-Regel.
2. **Regel (Angriffs-Objekt):** Das Angriffs-Objekt bekommt den Treffer gemeldet und entscheidet selbst, was folgt: verschwinden, weiterfliegen, sich das Ziel merken. Angriffe mit Lebensdauer (z. B. Welle) treffen jedes Ziel höchstens einmal und halten dafür eine Menge der getroffenen Ziele.
3. **Wirkung (Ziel):** Das Ziel wendet den Schaden in `take_damage(amount, source)` an. Unverwundbarkeit, Schild und später Resistenzen liegen beim Ziel.
