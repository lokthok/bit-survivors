# Architektur

## Projektstruktur

```
main.py                       Einstiegspunkt, ruft run_game() auf
game/
  config.py                   allgemeine Grundwerte: Debug, Fenster, Grafik, Raster, Kamera, Assets
  game_loop.py                Initialisierung, Sprite-Groups, Spielschleife
  data/                       nur Definitionen (Dictionaries), keine Logik
    enemy_data.py             ENEMY_DEFAULTS, ENEMY_DEFINITIONS
    weapon_data.py            WEAPON_DEFAULTS, WEAPON_DEFINITIONS: Waffen samt allen Werten ihrer Projektile
    projectile_style_data.py  PROJECTILE_STYLE_DEFAULTS, PROJECTILE_STYLES: Aussehen der Projektile (Gegner warm, Spieler kühl)
    player_data.py            PLAYER_DEFAULTS, PLAYER_DEFINITION
    map_data.py               MAP_DEFAULTS, MAP_DEFINITIONS
    animation_data.py         ANIMATION_DEFAULTS (je Typ), ANIMATION_DEFINITIONS: Voreinstellungen für Animationen (z. B. crumble_small)
  objects/                    alles, wovon es Instanzen im Spiel gibt
    game_object.py            GameObject: Basisklasse mit Anmeldung in den Groups, Position, Form, Kollision
    player.py                 Player
    enemy.py                  Enemy: baut sich aus einem Eintrag in ENEMY_DEFINITIONS
    weapon.py                 Weapon: baut sich aus WEAPON_DEFINITIONS, Takt, Reichweite, Zielwahl, erzeugt Projektile
    charge_display.py         ChargeDisplay: Zeichnen einer Waffe während des Aufladens (Ziellinie, entstehende Kugel, einfliegende Stücke)
    projectile.py             Projectile (Basis), Bullet, Wave; PROJECTILES ordnet projectile_type der Klasse zu
    animation.py              Animation: Partikel ohne Hitbox (z. B. Zerbröseln beim Tod), kein GameObject
    blast.py                  Blast: weiche Druckwelle an der Mündung beim Abfeuern, kein GameObject
    haze.py                   Haze: weicher Hauch, aus dem der Schweif der Kugeln besteht, kein GameObject
    map.py                    Spielfeld mit festen Grenzen
  systems/                    Werkzeuge und Logik über viele Objekte
    shapes.py                 Formen ohne Position, collide() für jede Form gegen jede Form
    camera.py                 Camera: folgt dem Spieler, liefert den Offset fürs Zeichnen
    grid.py                   Hintergrundraster aus Zeichen
    spawner.py                erzeugt Gegner außerhalb des Bildschirms
    collision.py              Körper schieben: separate() (Gegner untereinander), block_player() (Spieler gegen Gegner)
    combat.py                 can_hit(): Trefferregel, check_hits(): zentrale Trefferprüfung
    ai.py                     KI-Klassen (Bewegung, liest Waffenzustand), AI_TYPES ordnet ai_type der Klasse zu
    effects.py                Effekte bei Ereignissen (z. B. on_death), EFFECTS ordnet den Namen der Funktion zu
    presets.py                get_preset(): Animations-Voreinstellung holen, Typ prüfen, auf Standardwerte legen; get_style(): Projektilstil auf Standardwerte legen
    definitions.py            with_defaults(): Eintrag aus data/ auf seine Standardwerte legen, unbekannte und fehlende Schlüssel melden
    graphics.py               soften(): Weichzeichnen durch Verkleinern und geglättetes Vergrößern; draw_filled(); get_projectile_image(): vorgerenderte Projektilbilder
assets/                       Schriften, Grafiken, Sounds
tests/
  smoke_test.py               Rauchtest: Spiel ohne Fenster eine Minute Spielzeit laufen lassen, schlägt bei Absturz fehl
```

Drei Ordner, ohne Unterordner: `data/` enthält nur Definitionen für Inhalte (Gegner, Waffen, Spieler, Maps). `objects/` enthält alles, wovon es Instanzen im Spiel gibt. `systems/` enthält alles andere. Neue Gegner und Waffen sind Einträge in `data/`, keine neuen Klassen. `config.py` enthält nur allgemeine Grundwerte.

Alle Imports sind absolut und gehen vom Projektordner aus (`from game.systems.shapes import Rectangle`). Gestartet wird mit `uv run main.py` aus dem Projektordner.

## Spielschleife

Pro Frame:

1. Events verarbeiten
2. `updatable.update(dt)`: Bewegung und Logik aller Objekte; KI und Waffen werden vom Besitzer aufgerufen
3. `separate(enemies)`: überlappende Gegner auseinanderschieben
4. `block_player(player, enemies)`: Gegner können den Spieler nicht verschieben; läuft er in sie hinein, schiebt er sie mit halber Geschwindigkeit
5. `check_hits(projectiles, GameObject.all_objects)`: zentrale Trefferprüfung
6. Kamera folgt dem Spieler, Offset berechnen
7. Zeichnen: Raster, dann die Anzeigen aller Waffen unter den Objekten (`Weapon.draw()` → `ChargeDisplay.draw()`: Ziellinie), dann `drawable` nach Ebenen: Map, Druckwellen, Projektile und Schweif-Hauche auf 0 (in dieser Reihenfolge, weil innerhalb einer Ebene in Erzeugungsreihenfolge gezeichnet wird), Gegner und Spieler auf 1, Animationen auf 2, dann die Anzeigen aller Waffen über den Objekten (`Weapon.draw_front()` → `ChargeDisplay.draw_front()`: entstehende Kugel)
8. Bild anzeigen, `dt` aus `clock.tick()`

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`.

## Sprite-Groups

Jede Klasse hat ein Klassenattribut `containers`. Neue Exemplare tragen sich darüber automatisch in ihre Groups ein. Unterklassen erben es. `kill()` entfernt ein Objekt aus allen Groups.

- `updatable`: alles mit `update(dt)`, auch `Spawner` und `Animation`, die keine `GameObject`s sind
- `drawable`: alles mit `draw(screen, offset)`, als `LayeredUpdates` (Ebene über `_layer`)
- `enemies`: Gegner
- `projectiles`: Kugeln, Wellen und alle anderen Projektile
- `GameObject.all_objects`: jedes `GameObject`, unabhängig von `containers`; daraus wählen Waffen und Trefferprüfung ihre Ziele

## Koordinaten und Darstellung

- Spiellogik rechnet in Weltkoordinaten, nur `draw()` rechnet mit dem Kamera-Offset in Bildschirmkoordinaten.
- `GameObject.velocity`: Bewegung im letzten Frame in px/s. `Enemy` und `Player` setzen sie in `update()` aus der Positionsänderung.
- Gezeichnet wird bei gerundeter Position plus ganzzahligem Offset, damit nichts gegeneinander zittert.
- Der Spieler wird jeden Frame geglättet neu gezeichnet (Supersampling), weil er sich dreht.
- Gegner werden einmal pro Typ vorgerendert und danach nur noch geblittet (`Enemy.images`). `ENEMY_RENDER_MODE` in `config.py` wählt `"smooth"` (wie der Spieler) oder `"pixel"` (kleiner zeichnen, ohne Glättung vergrößern, Pixelgröße `ENEMY_PIXEL_SIZE` für alle Gegner gleich).
- Projektile werden einmal pro Form und Stil vorgerendert (`get_projectile_image()` in `systems/graphics.py`, Supersampling `PROJECTILE_SUPERSAMPLING`): weicher Schatten, radialer Verlauf aus gestapelten, mit `shrink()` verkleinerten Formen, weichgezeichneter Glanzpunkt oben links. Schrumpfende Projektile (Auflösen, Formphase) skalieren das fertige Bild. Mit `projectile_tail` > 0 (nur bei Kreisen) wird das Projektil zur Patronenkugel: vorne die runde Spitze, dahinter ein Körper von `projectile_tail` Radien mit flachem Ende. Hitbox ist nur der Kreis in der Spitze, also der Teil, der trifft; die Form selbst dreht sich nicht, nur das Bild. Es zeigt in Flugrichtung, gedreht wird in Schritten von `PROJECTILE_ANGLE_STEP` Grad, jedes Bild einmal pro Winkel zwischengespeichert. Der Glanzpunkt kommt erst nach dem Drehen dazu, das Licht fällt so immer von oben links. Das Raster wird pixelgenau gezeichnet.
- Der Rand von Gegnern besteht aus zwei gefüllten Formen: die volle Form in der Randfarbe, darüber die um `ENEMY_LINE_WIDTH` geschrumpfte Form (`shrink()` in `shapes.py`) in der Füllfarbe. Der Rand liegt dadurch ganz innerhalb der Hitbox.
- Trefferfeedback: Ein getroffener Gegner wechselt für `HIT_FLASH_DURATION` seine Farben. Das Bild dafür wird wie das normale einmal pro Typ vorgerendert und ersetzt es während des Effekts. Ein neuer Treffer startet den Effekt neu. `HIT_FLASH_MODE` wählt die Art:
  - `"swap"` (Standard): Rand und Kern tauschen ihre Farben.
  - `"invert"`: Jede Farbe `c` wird zu `255 - c`.
  - `"fixed"`: Rand in `HIT_FLASH_BORDER_COLOR`, Kern in `HIT_FLASH_CORE_COLOR`, für alle Gegner gleich.
- Farbregel: Bei allem, was getroffen werden kann (Gegner, Destructibles), ist der Rand deutlich heller als der Kern. Sonst ist der Farbtausch beim Treffer kaum zu sehen. Weitere Regeln im Abschnitt „Farbkonzept“.
- Der Spieler ist ein Sechseck, seine Hitbox ist der Inkreis. Er ist das einzige Objekt, das sich dreht.

## Farbkonzept

Verbindliche Quelle für Farben. Kommentare in `data/` verweisen hierher.

- **Freund und Feind über warm und kühl:** Angriffe von Gegnern sind warm (innen dunkles Rot, zum Rand Gold: glühende Energiekugel mit hellem Rand), Angriffe des Spielers kühl (Türkis mit deutlichem Grünstich, nie reines Blau; heller Kern). Projektile unterscheiden sich sonst über Form und Verhalten, nicht über weitere Farben.
- **Ein Stil pro Seite:** `PROJECTILE_STYLES` in `data/projectile_style_data.py` hat die Stile `"enemy_orb"` und `"player_orb"` (Namen wie bei den Waffen `<seite>_<aussehen>`); jede Waffe nennt ihren Stil in `projectile_style`. Der Stil liefert auch die Farbe von Schweif, Bröseln und Einschlag (`color`) und die helle Tönung der Effekte um den Schuss (`effect_color`: einfliegende Stücke, Druckwelle). Neue Waffen bekommen keine eigenen Farben, sondern einen der Stile.
- **Messing (`"enemy_brass"`):** dritter, warmer Stil für Patronenkugeln (`projectile_tail`), metallisch statt glühend: helles Messing in der Mitte, dunkles am Rand, kräftiger Glanzpunkt. Vorgesehen für eine spätere Gegnerwaffe, zurzeit von keiner Waffe benutzt.
- **Gewichtung nach dem Effektbudget:** Gegnerprojektile sind spielrelevant und dürfen satt und auffällig sein, die eigenen Schüsse sind Rückmeldung und bleiben dezenter.
- **Helle Level:** Jedes Projektil hat einen weichen, dunklen Schatten (`shadow`). Auf dunklem Grund ist er unsichtbar, auf hellem Grund trennt er das Projektil vom Hintergrund. Kein harter Comic-Rand.
- **Plastizität:** Radialer Verlauf von `center_color` zu `edge_color` und ein weicher Glanzpunkt oben links (`highlight`).
- **Gegner und Spieler:** Rand deutlich heller als der Kern (siehe Farbregel oben). Orange ist die Akzentfarbe des Spielers (Spitze des Sechsecks).
- **Farbsehschwäche:** vorerst nicht berücksichtigt; später eventuell ein umschaltbarer Farbsatz.

## Gestalten mit Formen

Alles Sichtbare wird aus gefüllten Formen gebaut, die übereinander liegen (volle Form, darüber verkleinerte Formen über `shrink()`), nicht aus Linien. Linien überlappen an den Ecken nicht sauber und ragen halb über die Form hinaus. Beispiele: Rand von Spieler und Gegnern, Verlauf der Projektile, Druckwelle.

## Formen und Kollision

- Formen: Kreis, Rechteck, Dreieck, Fünfeck, Sechseck. Dreieck, Fünfeck und Sechseck sind regelmäßig, ihre Größe ist der Abstand vom Mittelpunkt zu den Ecken. Dreieck und Fünfeck zeigen mit einer Ecke nach oben, das Sechseck mit Ecken nach links und rechts (oben und unten flach), das Rechteck steht achsenparallel.
- Die Form ist die Hitbox. Es gibt keine getrennten Hit-, Hurt- oder Pushboxen: Treffer, Wegschieben unter Gegnern und Spieler gegen Gegner benutzen dieselbe Prüfung.
- Formen drehen sich nicht. Ausnahme ist der Spieler, dessen Hitbox ein Kreis ist und deshalb von der Drehung nicht abhängt.
- `collide()` prüft jede Form gegen jede Form. Zuerst werden die Umkreise verglichen, nur bei Überlappung folgt der genaue Test nach dem Separating Axis Theorem. Das Ergebnis ist `None` oder der kürzeste Vektor, der das zweite Objekt aus dem ersten schiebt.
- `GameObject.collides_with(other)` fragt nur, ob sie sich berühren, `GameObject.get_push(other)` liefert den Schiebevektor.

## Kampfsystem

### Data-Driven Design

Komposition und Konfiguration statt tiefer Vererbung.

- Es gibt eine Klasse `Enemy`. Gegnertypen sind Einträge in einem Dictionary `ENEMY_DEFINITIONS` in `game/data/enemy_data.py`; der Schlüssel ist der Name des Typs. `Enemy` liest den Eintrag und baut sich daraus zusammen.
- Code braucht nur, was Verhalten hat:
  - Form: Objekt aus `shapes.py`. Der Eintrag nennt die aktive Form in `"shape"` und hat unter `"shapes"` einen eigenen Wertesatz für jede Form.
  - KI (`ai_type`): eine Klasse pro Verhaltensart, z. B. Verfolger, Abstandhalter
  - Waffen: Objekte, im Eintrag beim Namen genannt
- Alles andere sind Werte.
- Waffen folgen demselben Muster (`WEAPON_DEFINITIONS` in `game/data/weapon_data.py`). `WEAPON_DEFAULTS` listet alle Einstellungen einer Waffe mit ihrem üblichen Wert, `REQUIRED` heißt: kein üblicher Wert, jeder Eintrag muss ihn nennen. Ein Waffeneintrag nennt nur, was abweicht, in derselben Reihenfolge und unter denselben Überschriften: Gameplay (oft angepasst) zuerst, dann Identity, Look und Effects (einmal eingestellt). `Weapon` legt ihn mit `with_defaults()` (`systems/definitions.py`) auf die Standardwerte. Unbekannte Schlüssel (Tippfehler) und fehlende Pflichtschlüssel brechen sofort mit klarer Meldung ab. Dasselbe Muster gilt für alle Dateien in `data/`: Gegner (`ENEMY_DEFAULTS`, in `Enemy.__init__`), Spieler (`PLAYER_DEFAULTS`, in `Player.__init__`), Maps (`MAP_DEFAULTS`, in `run_game()`), Animationen (`ANIMATION_DEFAULTS` je Typ, in `get_preset()`) und Projektilstile (`PROJECTILE_STYLE_DEFAULTS`, in `get_style()`). Ein Angriff ist dadurch nicht an einen Träger gebunden: Spieler und Gegner tragen dieselben Waffen. Die Einträge tragen die Seite im Namen (`<seite>_<waffe>`, z. B. `player_rifle`, `enemy_rifle`, `enemy_wave`), weil sich Werte und Stil je Seite unterscheiden.
- Es gibt eine Klasse `Weapon`. Sie übernimmt Takt (Aufladen → Auslösen → Abklingzeit), Reichweite und Zielwahl und löst selbst aus, sobald ein gültiges Ziel in Reichweite ist. Die KI eines Gegners entscheidet die Bewegung und darf den Zustand seiner Waffen lesen und später steuern (z. B. stehen bleiben, solange eine Waffe mit `stand_while_charging` auflädt).
- Was die Waffe erzeugt, nennt `"projectile_type"`. Code pro Art gibt es nur bei den Projektilen (`Bullet` fliegt in seiner Richtung und dreht sich pro Frame höchstens um `projectile_turn_rate` × `dt` Grad zum Ziel, solange es lenkt (`homing`; endet nach `projectile_homing_time` Sekunden, `None` lenkt bis zum Ende), `Wave` wächst um den Träger). Beide verschwinden nach `projectile_lifetime`; `Bullet` löst sich dabei auf: In den letzten `projectile_dissolve_time` Sekunden ist es harmlos (`harmless`, die Trefferprüfung überspringt es), schrumpft und verliert nach und nach die Stücke der Voreinstellung in `projectile_expire_animation` (`None` für keine). Die Stücke behalten nur einen Teil (`inherit`) seiner Geschwindigkeit und bleiben dadurch zurück. Bei einem Treffer erzeugt `Bullet` an der Trefferstelle die Voreinstellung in `projectile_hit_animation` (Einschlag, Splitter fliegen zurück und bewegen sich mit dem Ziel mit, `carry`, damit es nicht in sie hineinläuft); tötet der Treffer das Ziel, stattdessen `projectile_kill_animation` (Splitter fliegen nach vorn durch). Ihre Werte stehen als `projectile_*` im Eintrag der Waffe.
- Mögliche Ziele sind alle Objekte in `GameObject.all_objects`, gefiltert mit `can_hit()`.
- Effekte bei Ereignissen stehen als Liste im Eintrag, z. B. `on_death` beim Gegner. Jeder Effekt ist ein Dictionary mit dem Namen in `"effect"` und seinen Werten. `EFFECTS` in `systems/effects.py` ordnet den Namen einer Funktion `(owner, values)` zu; `Enemy.die()` führt alle Effekte aus, bevor der Gegner verschwindet. Neue Effekte sind neue Funktionen, `Enemy` ändert sich dafür nicht.
- Vorhandene Effekte: `spawn` (Gegner erzeugen), `crumble` (Zerbröseln: eine `Animation` aus Brocken in Kern- und Randfarbe, die in Grüppchen auseinanderfliegen, abbremsen, optional nach oben treiben und ausblenden). Der Effekt nennt nur eine Voreinstellung aus `ANIMATION_DEFINITIONS` (`"animation": "crumble_small"`); dort stehen alle Werte, damit derselbe Stil für viele Gegner gilt. `Animation` ist allgemein gebaut und wird auch für den Zerfall von Projektilen (`bullet_decay`) und den Einschlag (`bullet_impact`, `bullet_pierce`) benutzt; Ein Teil der Stücke kann als enges Bündel in eine feste Richtung fliegen (`core_count`, `core_angle`, `core_spread`), der Rest in Grüppchen innerhalb `burst_angle`. Über `appear_delay` und `hold` können Stücke erst unsichtbar fliegen, dann aufploppen und kurz stillstehen (Standbild nur der Stücke, das Spiel läuft weiter).

Beispiel für den Aufbau eines Eintrags (Werte sind Platzhalter):

```python
ENEMY_DEFINITIONS = {
    "bit": {
        # Gameplay (required)
        "max_health": ...,
        "speed": ...,
        "ai_type": "chaser",
        "weapons": ["enemy_wave"],

        # Gameplay (changed)
        "on_death": [{"effect": "crumble", "animation": "crumble_small"}],

        # Look (required)
        "shape": "rectangle",
        "shapes": {"circle": {"radius": ...}, "rectangle": {"width": ..., "height": ...}, ...},
        "color": (...),
        "border_color": (...),
    },
}
```

`flying`, `tags`, `target_tags` und `immunities` stehen nicht im Eintrag: Der Bit übernimmt die Standardwerte aus `ENEMY_DEFAULTS` (am Boden, `{"enemy"}`, zielt auf `{"player"}`, keine Immunitäten).

### Tags

Jedes Objekt, das getroffen werden kann (Spieler, Gegner, Bodeneffekt), hat:

- `tags`: was das Objekt ist, z. B. `{"enemy"}`
- `flying`: Ebene, `True` (fliegend) oder `False` (am Boden), nie beides. Standard ist `False`.
- `immunities`: wogegen es immun ist, z. B. `{"melee"}`

Wer angreift, hat zusätzlich:

- `target_tags` (Träger): welche Fraktionen er treffen will, z. B. `{"player"}`. Waffen und Projektile übernehmen sie vom Träger.
- `reach` (Waffe): welche Ebenen die Waffe erreicht, z. B. `{"grounded", "flying"}` oder für Bodeneffekte `{"grounded"}`. Projektile übernehmen sie von der Waffe.
- `tags` (Waffe): die Angriffsart, z. B. `{"ranged"}`. Projektile übernehmen sie von der Waffe.

`can_hit(attacker, target)` in `systems/combat.py` erlaubt einen Treffer, wenn alle Bedingungen erfüllt sind:

1. Das Ziel ist weder der Angreifer noch sein Träger.
2. Fraktion: `target_tags` des Angreifers und `tags` des Ziels haben ein gemeinsames Element.
3. Ebene: `reach` des Angreifers enthält die Ebene des Ziels (`"flying"` oder `"grounded"`).
4. Immunität: `tags` des Angreifers und `immunities` des Ziels haben kein gemeinsames Element.

Fraktion und Ebene werden getrennt geprüft, weil der Träger entscheidet, wen er angreifen will, die Waffe aber, was sie erreicht. Waffen, Nah- wie Fernkampf, und Explosionen erreichen beide Ebenen. `flying` bedeutet nur, dass ein Objekt von Bodeneffekten nicht betroffen ist und nichts am Boden auslöst (Minen, Trittschalter, Giftpfützen); diese haben `reach` `{"grounded"}`.

Grundvokabular:

- Fraktionen: `player`, `enemy`, `hazard`, `destructible`
- Ebenen (für `reach`, nicht in `tags`): `grounded`, `flying`
- Angriffsart: `melee`, `ranged`

Zustände ändern Tags zur Laufzeit. Beispiel Verwirrung: Der Gegner bekommt `"enemy"` zusätzlich in seine `target_tags`. Beispiel Unsichtbarkeit: Das Ziel bekommt ein Tag wie `"invisible"`, das bestimmte Waffen ausschließt.

### Trefferablauf

Erkennen, Regel und Wirkung sind getrennt:

1. **Erkennen (zentral):** `check_hits()` prüft jeden Frame alle Projektile gegen alle Objekte: Tag-Regel (`can_hit`), dann Kollision (Form gegen Form). Ziele, die im selben Frame schon gestorben sind, werden übersprungen, damit Effekte beim Tod nicht doppelt laufen.
2. **Reaktion (Angriffs-Objekt):** `on_hit(target)`: Das Angriffs-Objekt bekommt den Treffer gemeldet und entscheidet selbst, was folgt: verschwinden, weiterfliegen, sich das Ziel merken. Angriffe mit Lebensdauer (z. B. Welle) treffen jedes Ziel höchstens einmal und halten dafür eine Menge der getroffenen Ziele.
3. **Wirkung (Ziel):** Das Ziel wendet den Schaden in `take_damage(amount, source)` an. Unverwundbarkeit, Schild und später Resistenzen liegen beim Ziel.

### Mündung, Formphase und Druckwelle

- `Weapon.muzzle(target)` liefert Mündungsposition und Schussrichtung: `muzzle_offset` Pixel vom Mittelpunkt des Trägers auf der Linie zum Ziel. Sie wird bei jedem Aufruf neu berechnet und wandert deshalb am Rand mit, wenn sich Träger oder Ziel bewegen. Projektile entstehen an der Mündung (Offset 0 = Mittelpunkt, z. B. bei der Welle).
- Formphase (`charge_animation`, Voreinstellung z. B. `bullet_gather`): Während `charge_time` blenden um die Mündung einige Stücke ein und fliegen hinein, gleichzeitig wächst dort die Kugel von 0 auf volle Größe; bei Fortschritt 1 wird abgefeuert. Beides ist nur Zeichnung in `ChargeDisplay.draw_front()`, ohne Hitbox; `Weapon` ruft beim Start des Aufladens `ChargeDisplay.start()` auf. Die Stücke speichern nur ihren Startversatz zur Mündung, Position = Mündung + Versatz × (1 − Fortschritt).
- Druckwelle (`muzzle_animation`, Voreinstellung z. B. `muzzle_blast`): `fire()` erzeugt vor dem Projektil einen `Blast`. Er fragt jeden Frame `weapon.muzzle(target)` und bleibt dadurch am Träger und auf das Ziel ausgerichtet. Das weiche Bild (Kegel mit nach innen gewölbten Seiten, `curve`) wird einmal pro Voreinstellung vorgerendert (`Blast.images`, Unschärfe über `smoothscale` klein und wieder groß), pro Frame nur gestreckt (Wachsen), in der Breite leicht schwankend (Wabern), gedreht, abgedunkelt (Ausblenden) und mit `BLEND_ADD` aufgehellt statt deckend gezeichnet.
- Schweif (`projectile_trail_animation`, Voreinstellung z. B. `bullet_trail`): Eine fliegende `Bullet` hinterlässt alle `interval` Sekunden einen `Haze` knapp hinter sich, leicht seitlich gestreut, in ihrer eigenen Farbe. Hauche, die innerhalb eines Frames fällig waren, werden dorthin gesetzt, wo die Kugel zu ihrem Zeitpunkt war; der Abstand bleibt so bei jeder Bildrate gleich. Jeder Hauch schrumpft (`grow` < 0) und blendet aus, der Schweif läuft dadurch dünn aus. Bild und Zeichnen wie bei `Blast`: einmal weichgezeichnet vorgerendert (`Haze.images`), mit `BLEND_ADD` aufgehellt. Beim Auflösen der Kugel endet der Schweif.
- Typen der Voreinstellungen: Jede Voreinstellung in `ANIMATION_DEFINITIONS` nennt in `"type"`, welcher Effekt sie zeichnen kann (`particles`: `Animation`, `blast`: `Blast`, `gather`: `ChargeDisplay.draw_gather()`, `trail`: `Haze`). Code holt Voreinstellungen nur über `get_preset(name, typ)` in `systems/presets.py`, das sie auf die Standardwerte ihres Typs in `ANIMATION_DEFAULTS` legt; Projektilstile entsprechend nur über `get_style(name)`; nennt ein Eintrag eine Voreinstellung des falschen Typs, bricht das sofort mit einer klaren Meldung ab. Eine Zuordnung Typ → Klasse wie bei `PROJECTILES` gibt es nicht, weil die Effekte unterschiedliche Argumente brauchen und nie über den Typ erzeugt werden.
- Die Druckwelle zeigt auf ihr Projektil (`Blast.follow()`), nicht auf das Ziel: Eine lenkende Kugel weicht von der Linie Träger–Ziel ab. Ist das Projektil weg, behält sie die letzte Richtung. `Weapon.muzzle_towards(point)` liefert dafür die Mündung zu einem beliebigen Punkt.
