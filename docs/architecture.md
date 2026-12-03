# Architektur

## Projektstruktur

```
main.py                 Einstiegspunkt, ruft run_game() auf
game/
  settings.py           Konstanten: Fenstergröße, Geschwindigkeiten, Radien, Farben, Raten
  game_loop.py          Initialisierung, Sprite-Groups, Spielschleife
  core/                 Basisklassen ohne Spielinhalt
    circleshape.py      CircleShape: Position, Geschwindigkeit, Radius, Kreis-Kollision
    rectangleshape.py   RectangleShape: Position, Breite, Höhe, Kollision Kreis gegen Rechteck
    camera.py           Camera: folgt dem Spieler, liefert den Offset für das Zeichnen
  entities/             Objekte mit Position in der Welt
    player.py
    enemies/
      bit.py            Standardgegner
  maps/
    map.py              Spielfeld mit festen Grenzen
    grid.py             Hintergrundraster aus Zeichen
  weapons/              Waffen und Projektile
    weapon.py           Weapon: Basisklasse, Abklingzeit, Reichweite, Zielwahl
    bullet.py           Bullet: Projektil der Rifle, verfolgt sein Ziel
  systems/              Logik, die viele Objekte steuert
    spawner.py          Erzeugt in festen Abständen Gegner außerhalb des Bildschirms
    separation.py       Schiebt überlappende Gegner auseinander
assets/                 Schriften, Grafiken und Sounds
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
3. Gegner auseinanderschieben (`separate`). Gefeuert wird in Schritt 2: `Player.update()` ruft `update(dt)` bei jeder Waffe in `self.weapons` auf
4. Kamera folgt dem Spieler, Offset einmal pro Frame berechnen
5. Bildschirm leeren, Raster und alle Objekte aus `drawable` mit dem Offset zeichnen
6. Kollisionen prüfen
7. Bild anzeigen, `dt` aus `clock.tick()` berechnen (ohne festes Limit, VSync begrenzt die Bildrate)

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`, damit die Spielgeschwindigkeit nicht von der Framerate abhängt.

## Sprite-Groups und `containers`

| Group | Inhalt | Zweck |
|---|---|---|
| `updatable` | alles mit Logik | einmal pro Frame `update(dt)` |
| `drawable` | alles Sichtbare | einmal pro Frame `draw(screen, offset)` |
| `bits` | Gegner | Kollisionsprüfung, Zielsuche, Separation |
| `bullets` | Projektile | Kollisionsprüfung |

Jede Klasse bekommt ein Klassenattribut `containers` mit den Groups, in die neue Exemplare automatisch eingetragen werden:

```python
Bit.containers = (bits, updatable, drawable)
```

`CircleShape.__init__` und `RectangleShape.__init__` übergeben `containers` an `pygame.sprite.Sprite.__init__`. Unterklassen erben `containers`: Wird es auf einer Basisklasse wie `Enemy` gesetzt, landen alle Gegnertypen automatisch in den richtigen Groups, ohne dass `game_loop.py` die einzelnen Typen kennen muss.

`kill()` entfernt ein Objekt aus allen Groups.

## Koordinatensysteme

Das Spielfeld ist größer als das Fenster, und die Kamera folgt dem Spieler. Dafür gibt es zwei Koordinatensysteme:

- **Weltkoordinaten:** Position eines Objekts auf dem Spielfeld. Alle Spiellogik (Bewegung, Kollision, Reichweite, Zielsuche) rechnet ausschließlich hier.
- **Bildschirmkoordinaten:** Position auf dem Fenster. Nur das Zeichnen rechnet hier.

Umrechnung über den Kamera-Offset:

```
offset = fenstermitte - kamera_position
bildschirm = welt + offset
```

`Camera.follow()` übernimmt eine Kopie der Spielerposition und begrenzt sie so, dass höchstens `CAMERA_MARGIN` Pixel außerhalb des Spielfelds sichtbar sind. Am Rand bleibt die Kamera stehen, der Spieler läuft allein bis an die Grenze weiter. Objekte bekommen beim Zeichnen den Offset übergeben, statt selbst die Kamera zu kennen.

## Rendering

- Weltpositionen bleiben Floats. Gezeichnet wird bei gerundeter Position plus ganzzahligem Offset (`CircleShape.screen_position()`, `RectangleShape.get_rect()`). So landen alle Objekte nach derselben Regel auf Pixeln und zittern nicht gegeneinander.
- VSync über `pygame.SCALED` und `vsync=1`, Bildrate ohne festes Limit.
- Der Spieler wird mit Supersampling gezeichnet: vierfach groß auf eine transparente Fläche, dann mit `smoothscale()` verkleinert. Der Nachkommaanteil der Position wird dabei mitgerechnet, damit er sich auch diagonal ohne Treppeneffekt bewegt. Alle anderen Objekte bleiben pixelgenau.
- Zeichenreihenfolge über Ebenen: `drawable` ist eine `pygame.sprite.LayeredUpdates`. Eine Klasse legt ihre Ebene mit dem Klassenattribut `_layer` fest (Standard 0). Der Spieler liegt auf Ebene 1, damit Projektile unter ihm hervorkommen.
- Farben als RGB-Konstanten in `settings.py`.

## Kollision

- Projektile sind Kreise, Gegner haben unterschiedliche Formen.
- Der Spieler wird als Sechseck gezeichnet, die Spitze zeigt die Blickrichtung. Seine Hitbox ist der Inkreis (Radius = 0,866 × Abstand Mitte–Ecke). Ein Kreis bleibt beim Drehen gleich, deshalb gilt die Regel „Formen drehen sich nicht“ weiter.
- Die Hitbox des Spielers hängt nicht vom Aussehen ab. Skins und angebaute Teile des Antriebs (Ketten, Düsen, Beine) haben keine eigene Hitbox.
- Gegner drehen sich nicht, Formen bleiben achsenparallel.
- Geprüft wird nur „Kreis gegen Form“: Jede Formklasse hat eine Methode, die einen Kreis gegen sich prüft.
  - Kreis: Abstand der Mittelpunkte
  - Rechteck: Kreismittelpunkt auf das Rechteck begrenzen, Abstand zum Kreismittelpunkt < Radius (umgesetzt in `RectangleShape.collides_with()`)
  - Raute: per Betrag in den ersten Quadranten spiegeln, dann Innen-Test bzw. Abstand Punkt–Strecke
  - Zusammengesetzte Formen (z. B. Tetris-Teil): Liste von Rechtecken
- Gegner: Treffer 1:1 zur Grafik, kein Aufschlag auf Projektilradien. Treffen soll großzügig wirken.
- Spieler: Hitbox bewusst kleiner als die Grafik, die Ecken des Sechsecks haben keine Hitbox. Getroffen werden soll fair wirken.
- Gegnerangriffe (z. B. die Welle des Bits) sind Kreise und nutzen denselben Test.
- Gegner untereinander: Pushbox-Kreis (`push_radius`), überlappende Gegner werden je zur Hälfte auseinandergeschoben (`separate()`).
- Später nötig: räumliches Raster (Broad Phase), sobald die Gegnerzahlen steigen. Tunneling bei sehr schnellen Projektilen beachten.

## Trennung von Logik und Darstellung

Spiellogik arbeitet auf einer flachen 2D-Ebene. Nur `draw()` entscheidet, wie ein Objekt aussieht. Dadurch lässt sich die Optik später austauschen (z. B. pseudo-isometrische geometrische Formen oder eine Portierung nach OpenGL), ohne die Spiellogik anzufassen.


## Geplante Architektur

Grundlage für das [Spielkonzept](concept.md). Die Reihenfolge der Umsetzung steht in der [Roadmap](ROADMAP.md).

### Komposition statt Vererbung

- `Player` ist eine Hülle mit Position, Lebenspunkten, Begrenzung auf das Spielfeld, `update` und `draw`.
- Was einen Charakter ausmacht, bekommt `Player` von außen übergeben.
- **Charakterdefinition als Daten** (Dictionary oder `@dataclass`): Name, Grundwerte, Startausrüstung, Farbe, Form. Charaktere, die sich nur in Werten unterscheiden, brauchen keine eigene Klasse.
- **Strategy-Muster** für austauschbares Verhalten:
  - Antrieb (Beine, Räder, Ketten, Schweben) als eigene Klassen mit gemeinsamer Methode. Er ist Teil der Ausrüstung.
  - Mobilitätsmodul ebenso als austauschbares Objekt.
  - Form (Sechseck) als Objekt, das die Eckpunkte liefert. `draw` bleibt im `Player`.
  - Eine Strategy-Klasse wird erst eingeführt, wenn es die zweite Variante gibt.

### Formen

- Formen sind eigene Klassen in `game/core/shapes.py` (`Rectangle`, später weitere). Sie kennen nur ihre Maße, keine Position. Die Position wird bei jedem Aufruf übergeben.
- Jede Form hat `collides_with(position, other)` für den Test Kreis gegen Form.
- `Enemy` erbt nur von `pygame.sprite.Sprite`, hält die Form in `self.shape` und reicht `collides_with()` an sie weiter. Neue Gegnerformen ändern dadurch `Enemy` nicht.
- `RectangleShape` entfällt, sobald `Bit` auf `Enemy` umgestellt ist. `CircleShape` bleibt vorerst die Basisklasse für Spieler und Projektile.

### Waffen

- `Player` hält eine Liste `self.weapons` und ruft jeden Frame bei jeder Waffe dieselbe Methode auf, ohne den konkreten Waffentyp zu kennen.
- Festgelegt ist nur diese Schnittstelle. Wie eine Waffe wirkt, entscheidet sie selbst.
- Waffen werden dem `Player` übergeben und nicht von ihm selbst erzeugt.
- Zielauswahl: Gegner in Reichweite nach Abstand sortieren und die ersten `n` nehmen. Ein zusätzliches Projektil heißt `n + 1` und trifft dann das nächste Ziel in der Reihenfolge.

### Gegnerangriffe

- Gegner verursachen Schaden über eigene Angriffe. Kontaktschaden ist eine optionale Eigenschaft einzelner Gegnertypen.
- Ein Angriff ist eine Schleife aus Zuständen mit Timer: Verfolgen → Aufladen (sichtbar) → Auslösen (Hitbox, z. B. Welle als Kreis) → Abklingzeit → Verfolgen.
- Die Hitbox des Angriffs wird mit dem Kollisionstest Kreis gegen Form gegen den Spieler geprüft.
- Fernangriffe (Byte) nutzen Projektile wie die Waffen des Spielers, mit dem Spieler als Ziel.

### Werte und Modifikatoren

- Konstanten in `settings.py` sind Grundwerte und werden nie verändert.
- Endwert = (Grundwert + Summe der festen Boni) × (1 + Summe der Prozentboni).
- Ausrüstung, Meta-Progression, Modulschaden und spätere Run-Boni sind nur verschiedene Quellen für Modifikatoren.
- Regel ab sofort: Konstanten werden nur in `__init__` gelesen und Instanzattributen zugewiesen. Die Logik arbeitet ausschließlich mit `self.…`. So bleibt der spätere Umbau auf berechnete Werte auf eine Stelle beschränkt.

### Ereignisse

- Ereignisse werden als Objekte an einen zentralen **Event Bus** geschickt (Observer- bzw. Publish/Subscribe-Muster).
- Ein Ereignis hat einen Typ (z. B. `enemy_killed`, `player_damaged`, `shield_hit`) und trägt alle zugehörigen Daten als Attribute mit: Gegner, Position, Schadensquelle, Waffe, Zeitpunkt.
- Ein Trigger meldet sich für einen Ereignistyp an und besteht aus einer Bedingung und einer Wirkung.
- Ausgelöste Ereignisse werden über eine **Warteschlange im nächsten Frame** verarbeitet und nicht sofort rekursiv. Endlosschleifen werden dadurch zu einem Effekt, der jeden Frame feuert, statt zum Absturz zu führen. Begrenzung über Abklingzeiten pro Trigger.
- Modulschaden, Fortschrittsleiste und Kill-Zähler hängen sich an Ereignisse.
- Vorbereitung ab Meilenstein 2: Jede Zustandsänderung läuft über genau eine Methode (`take_damage()`, `die()`), nie über `kill()` direkt im Game Loop. `take_damage()` bekommt neben dem Betrag auch die Quelle.
