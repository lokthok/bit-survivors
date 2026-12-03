# Gegner

## Aktueller Stand

Einziger Gegnertyp im Spiel ist `Bit` (`game/entities/enemies/bit.py`), ein Quadrat auf Basis von `RectangleShape`. Es läuft direkt auf den Spieler zu. `Spawner` (`game/systems/spawner.py`) erzeugt in festen Abständen Bits im Abstand `SPAWN_DISTANCE` um den Spieler, außerhalb des Bildschirms. `separate()` (`game/systems/separation.py`) schiebt überlappende Gegner auseinander. Ein Treffer entfernt Bit und Schuss sofort, Lebenspunkte gibt es noch nicht.

## Geplante Struktur

Eine Datei pro Gegnertyp im Paket `game/entities/enemies/`:

```
enemies/
  __init__.py      sammelt alle Gegnertypen
  base.py          Basisklasse Enemy
  <typ>.py         ein konkreter Gegner pro Datei
```

### Basisklasse `Enemy`

Erbt von einer Formklasse (`RectangleShape`, später weitere) und enthält alles, was jeder Gegner hat:

- Lebenspunkte (`max_hp`, `hp`)
- Geschwindigkeit
- Angriff als Schleife aus Zuständen mit Timer (siehe Verhalten)
- optional Kontaktschaden, nur bei einzelnen Gegnertypen
- Ziel (der Spieler)
- `take_damage(amount, source)` und `die()`. Der Tod läuft nur über `die()`, nie über `kill()` im Game Loop, damit später Ereignisse daran hängen können.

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

Gegner verursachen standardmäßig keinen Kontaktschaden, sondern greifen mit angekündigten Angriffen an. Ein Angriff ist eine Schleife aus Zuständen mit Timer: verfolgen → aufladen (sichtbar) → auslösen → Abklingzeit → verfolgen. Gegner können den Spieler körperlich blockieren, ohne Schaden zu verursachen. Kontaktschaden ist eine Eigenschaft einzelner Gegnertypen, z. B. brennender Gegner, die man erkennbar nicht berühren darf.

### Grundgegner

- **Bit:** kleines Quadrat, Nahkämpfer. Läuft auf den Spieler zu, lädt sich in dessen Nähe sichtbar auf und sendet eine kleine Welle um sich aus. Wer in der Welle steht, wird getroffen. Danach folgt eine Abklingzeit, das Bit verfolgt den Spieler weiter und greift erneut an, bis es zerstört wird.
- **Byte:** liegendes Rechteck, Fernkämpfer. Schießt auf den Spieler. Beim Tod zerbricht es. Die intakt gebliebenen Bits (Standard 1–3, mit Modifikatoren bis zu 8) werden in zufällige Richtungen weggeschleudert, wackeln kurz und verhalten sich danach wie normale Bits. Zustände: weggeschleudert → wackeln → verfolgen.

### Weitere Verhaltensmuster

- **Fernkämpfer:** halten Abstand zum Spieler, folgen nur, wenn die Distanz zu groß wird, und greifen aus der Ferne an. Zielverhalten: entweder direkt auf die aktuelle Position oder mit Vorhalten auf die voraussichtliche Position.
- **Zusammenstellungen:** Gegner haben Rollen und wirken zusammen, z. B. Blocker und Ablenker zusammen mit einem Virus, oder Angriffe von zwei Seiten gleichzeitig.
- **Konter:** Gegnertypen, die gegen Nahkampf bzw. Fernkampf stark sind (siehe [concept.md](concept.md)).

## Spawning und Wellen

Im Spielkonzept ist jeder Kampf ein Raum im Level. Ein Kampfraum ist geschafft, wenn die Fortschrittsleiste über eine festgelegte Zahl an Kills voll ist. Die folgenden Mechanismen steuern, welche Gegner innerhalb einer Map auftauchen.

Der Spawner hält eine Tabelle statt fest verdrahteter Klassen:

```python
# (ab Sekunde, Gegnertyp, Gewicht)
SPAWN_TABLE: list[tuple[float, type[Enemy], int]] = [
    (0, Bat, 5),
    (30, Skeleton, 2),
]
```

Aus allen Einträgen, deren Startzeit erreicht ist, wird gewichtet zufällig gewählt.

Standardgegner spawnen im Umkreis um den Spieler, immer außerhalb des sichtbaren Bereichs. Das Auftauchen eines Gegners soll nie zu sehen sein. Einzelne Gegner wie Bosse können dagegen an festen Stellen der Map stehen.

Geplant:

- Spawnrate und Gegnerstärke steigen mit der Spielzeit
- Feste Wellen zu bestimmten Zeitpunkten, mit Ankündigung
- Wellen, die durch Ereignisse ausgelöst werden: Item aufsammeln, bestimmten Bereich betreten

## Ideen

### Thema: kaputte Daten

Optik angelehnt an das Hacking-Minispiel aus Nier: Automata. Gegner stellen abstrakt technische Bausteine dar: kaputte Bits, Dateifragmente, fehlerhafte Berechnungen, Schadsoftware. Der Begriff liefert jeweils das Verhalten mit.

**Standard und Schwärme**

- **Kaputtes Bit:** Rechteck mit 0 oder 1, eine Ecke abgebrochen oder angerissen. Optik-Idee für den Standardgegner Bit.
- **Byte:** größer, zerfällt beim Tod in mehrere Bits (siehe Grundgegner).
- **Spam:** viele, schnell, kaum Lebenspunkte. Schwarmgegner.
- **Bug:** läuft im Zickzack statt direkt auf den Spieler zu, schwer zu treffen.

**Besondere Mechaniken**

- **Virus:** greift den Spieler nicht direkt an, sondern wandert über die Map und sucht andere Gegner.
  - Hat er ein Ziel gewählt, zeigt ein Leuchteffekt, welchen Gegner er anpeilt. Danach wird er schneller.
  - Erreicht er das Ziel, infiziert er es: Der Gegner wird zur Virusvariante mit leicht erhöhten Werten (Lebenspunkte, Geschwindigkeit usw.).
  - Stirbt ein infizierter Gegner, platzt eine Virusblase und setzt neue Viren frei, die Gegner in der Nähe infizieren können.
- **Wurm:** Kette aus Segmenten, die dem Kopf folgen. Jedes Segment hat eigene Lebenspunkte.
- **Speicherleck:** hinterlässt eine wachsende Fläche, die Schaden macht oder verlangsamt.
- **Glitch:** teleportiert sich kurze Strecken und flackert.
- **Trojaner:** sieht aus wie ein Beute-Gegenstand und greift an, wenn der Spieler ihn einsammeln will.
- **Deadlock:** zwei verbundene Gegner. Stirbt nur einer, belebt der andere ihn wieder; beide müssen kurz nacheinander sterben.
- **Endlosschleife:** kreist um einen festen Punkt statt den Spieler zu verfolgen und versperrt Wege.

**Fernkämpfer und Stationäre**

- **Ping:** hält Abstand und schießt Pakete.
- **Firewall:** stationär. Wand oder Geschütz, das einen Bereich abriegelt.

**Bosse**

- **Stack Overflow:** stapelt sich zu einem Turm, der immer höher wird; oben fallen Teile ab.
- **Rootkit:** taucht in den Boden ab, ist dann unverwundbar und taucht an anderer Stelle wieder auf.

### Weitere Ideen

- **Stationäre Gegner:** Geschütze, die an einer Stelle spawnen, nicht laufen können und aus der Ferne angreifen.
- **Unregelmäßige Form:** Gegner als Brocken mit Dellen statt als saubere Kreise. Nur die Darstellung ändert sich, die Hitbox bleibt ein Kreis.
- **Weit entfernte Gegner:** offen, ob Gegner verschwinden oder versetzt werden, wenn der Spieler sich weit von ihnen entfernt. Alle Gegner töten zu müssen, wäre die strengere Variante.
- **Getarnte Gegner:** setzen sich unauffällig in die Wandstruktur des jeweiligen Levelthemas und springen den Spieler an, wenn er in die Nähe kommt.
- **Mimik:** Truhe, die sich beim Öffnen als Gegner entpuppt.
- **Sicherheitssysteme:** Kameras und Geschütze mit Sichtkegel. Kameras drehen sich hin und her und alarmieren Gegner in der Nähe, Geschütze schießen nach einem Warnton. Zerstören, umfahren oder hacken und übernehmen.
- Grundregel: Standardgegner sind ohne Upgrades langsamer als der Spieler.

## Schaden und Treffer

- Jede Waffe verursacht Schaden über `take_damage(amount, source)`.
- Getroffene Gegner blinken kurz auf.
- Bei Kollisionsprüfungen bricht die Schleife über Projektile ab, sobald ein Gegner tot ist (`if not enemy.alive(): break`). Sonst kann derselbe Gegner im selben Frame mehrfach sterben.
- Getötete Gegner zählen zur Fortschrittsleiste der Map und können Beute fallen lassen (Gegenstände, Tresor-Marken, Währung).
