# Architektur

## Wozu diese Datei da ist

Hier stehen die Regeln und Gestaltungsprinzipien, an die sich jede Änderung am Code hält, auch wenn der Code allein sie nicht zeigt. Wie etwas umgesetzt ist (Dateien, Abläufe, Werte, Parameter), zeigt der Code selbst. Eine neue Regel kommt hierher, wenn man ohne sie beim Lesen des Codes davon abweichen könnte.

Die vollständige Wissensquelle des Projekts ist die Gesamtdokumentation außerhalb des Repos (Obsidian): Ideen, Entscheidungen mit Begründung, Backlog, der ausführliche technische Stand und die Entwicklung des Projekts samt verworfener Varianten. Neue Ideen, Pläne, Entscheidungen und Abweichungen von einem früheren Plan, die die Commits nicht vollständig zeigen, werden René genannt, damit er sie dort festhält. Wird etwas aus der Gesamtdokumentation gebraucht oder ist eine Regel unklar: nachfragen, René gibt dann den passenden Teil herein.

## Aufbau

- **Drei Ordner ohne Unterordner:** `data/` enthält nur Einträge (Dictionaries) ohne Logik, `objects/` alles, wovon es Instanzen im Spiel gibt, `systems/` alles andere.
- **Inhalte sind Daten:** Neue Gegner, Waffen, Maps, Projektilstile und Effekt-Voreinstellungen sind Einträge in `data/`, keine neuen Klassen. Code gibt es nur für Verhalten (Formen, KI-Arten, Projektilarten, Effekte); ein Dictionary ordnet den Namen im Eintrag der Klasse oder Funktion zu.
- **Allgemeine Struktur ab dem ersten Fall:** Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.
- **Standardwerte:** Jede Datei in `data/` hat ein `*_DEFAULTS` mit allen Einstellungen; `REQUIRED` muss jeder Eintrag setzen. Einträge nennen nur Pflichtwerte und Abweichungen, gruppiert nach Gameplay, Identity, Look, Effects. Neue Einstellungen kommen zuerst in `*_DEFAULTS`.
- **Namen:** Waffen und Projektilstile heißen `<seite>_<name>` (`player_…`, `enemy_…`).
- **Grundwerte:** Werte aus `config.py` und `data/` werden nur in `__init__` gelesen, Instanzattributen zugewiesen und nie verändert; die Logik arbeitet nur mit `self.…`.
- **Objekte und Systeme:** Ein Objekt hält, was es ist (Werte, Zustand), und wie es aussieht (`draw`). Regeln, die für mehrere Arten von Objekten gelten, stehen als Funktionen in `systems/` und arbeiten über Attribute, nie über den Typ. Keine Elternklasse für gemeinsames Verhalten.
- **Kampfregeln an einer Stelle:** Schaden, Heilung und Tod laufen über `take_damage(target, amount, source)`, `heal(target, amount)` und `die(target)` in `systems/combat.py`, nie über `kill()` direkt. Welche Attribute ein Objekt dafür braucht, steht im Kopf von `combat.py`. Was sich je Objekt unterscheidet (unsterblich, Unverwundbarkeit, was beim Tod passiert, ob es danach verschwindet), sind Werte in `data/`.
- **Sprache:** Das Spiel ist vollständig Englisch: Code, Namen, Kommentare, Event-Typen und Keys, Ausgaben im Terminal, Kampflog und alle Texte im Spiel. Deutsch ist nur die Dokumentation in `docs/` und die README.
- **Kommentare** im Code als eigene Zeilen oder Überschriften über dem Code, nicht hinter Codezeilen.
- **Imports** absolut vom Projektordner aus.
- **Rauchtest** `uv run python tests/smoke_test.py` nach jedem Umbau.

## Spielschleife und Zeit

- **Fester Zeitschritt:** Die Spiellogik läuft in gleich großen Schritten von `1 / LOGIC_RATE` Sekunden, unabhängig von der Bildrate. `update(dt)` bekommt immer diese Schrittlänge.
- **Werte in Sekunden, nie in Schritten oder Frames:** Zeiten in Sekunden, Strecken in Pixeln, Geschwindigkeiten in px/s. Kein Wert und kein Code zählt Logikschritte, damit `LOGIC_RATE` änderbar bleibt.
- **Zufall:** Zufall, der die Spiellogik beeinflusst, kommt aus einem Generator mit festem Startwert; rein optischer Zufall (Partikel, Schweif) aus einem eigenen Generator. So bleibt das Spiel wiederholbar (Replays, Tests).
- **Interpoliertes Zeichnen:** `draw()` zeichnet bewegte Objekte zwischen ihrer Position vor und nach dem letzten Logikschritt. Die Logik selbst rechnet nie mit interpolierten Werten.

## Ereignisse

- **Jedes Ereignis im Spiel wird gemeldet, ohne Ausnahme nach Bedeutung.** Die Methode, die ein Ergebnis herbeiführt (Schaden, Heilung, Auffüllen, Tod, Schuss, Erscheinen eines Gegners, später auch Treffer an Deko-Objekten), meldet es im selben Zug mit `add_event(typ, daten)`. Auch was abgewehrt oder ignoriert wird, ist ein Ereignis (z. B. `"hit_ignored"` mit Grund). Das gilt für jede neue Methode dieser Art.
- **Erfassen und Anzeigen sind getrennt.** Die Warteschlange fängt alles auf; was sichtbar wird, entscheiden die Zuhörer (z. B. blendet ein Kampflog im Spiel Deko-Treffer aus).
- **Laufende Zustände werden nicht gemeldet.** Position, Zielen, Alter und Timer, die in jedem Logikschritt neu berechnet werden, erzeugen keine Meldung, ebenso reine Optik (Partikel, Schweif, Blitz). Abläufe werden über aufgezeichnete Eingaben nachvollziehbar (fester Zeitschritt, `LOGIC_SEED`). Gemeldet werden die einmaligen Ereignisse darum herum, z. B. Ziel gewählt, Bereich betreten, Dash, Rückstoß.
- **Gemeldet wird an genau einer Stelle:** in der Funktion oder Methode, über die die Zustandsänderung läuft (siehe Aufbau), nicht beim Aufrufer. Ein Tod wird in `die()` gemeldet, nicht dort, wo `die()` aufgerufen wird; ein neuer Gegner in `Enemy.__init__`, nicht im Spawner.
- **Zeitpunkt in der Methode:** nach der Zustandsänderung, die gemeldet wird, und vor allem, was daraus folgt. Ein Treffer wird nach dem Abzug des Schadens gemeldet und vor Tod oder Auffüllen, damit die Reihenfolge in der Warteschlange stimmt.
- **Die meldende Methode kennt keine Zuhörer.** Regeln bleiben in ihren Methoden; Reaktionen (Kampflog, Sound, Statistik, Trigger) melden sich mit `add_subscriber` an. Für eine neue Reaktion ändert sich die meldende Methode nicht.
- **Aufbau einer Meldung:** Typ als String, Daten als Dictionary. Objekte kommen als Referenz hinein, Werte, die sich bis zur Verarbeitung ändern können (z. B. Leben), als Zahl.
- **Keine Wiederholung über Meldungen hinweg:** Was eine frühere Meldung schon enthält, steht in der folgenden nicht noch einmal. `"died"` nennt keinen Angreifer, der steht im `"hit"` direkt davor.
- **Abarbeitung:** `call_subscribers()` einmal pro Logikschritt direkt nach `check_hits()`. Meldungen, die beim Abarbeiten entstehen, kommen im nächsten Schritt dran.

## Kampfsystem

- **Waffen sind nicht an einen Träger gebunden:** Eine Waffe braucht vom Besitzer nur `position` und `target_tags`. Spieler und Gegner tragen dieselbe Klasse `Weapon`.
- **Waffe und Projektil getrennt:** Die Waffe feuert und erzeugt das Projektil; das Projektil bewegt sich und trifft. Wann und auf wen gefeuert wird, entscheidet beim Spieler die Waffe selbst, beim Gegner die KI.
- **Spieler und Gegner unterscheiden sich in der Steuerung der Waffen.** Die Waffen des Spielers arbeiten selbstständig, solange sie eingeschaltet sind; die Steuerung des Spielers beschränkt sich auf Bewegung und Interaktion (z. B. Markieren, Hacken, Kontrolleffekte), nie auf Schaden.
- **Die KI ist das ganze Verhalten eines Gegners:** Bewegung und Angriff, also ob, wann und wen er angreift. Ein Gegner muss aufhören können anzugreifen.
- **Effekte bei Ereignissen** (z. B. `on_death`) stehen als Liste im Eintrag, bei Gegnern wie beim Spieler. Neue Effekte sind neue Funktionen in `systems/effects.py`, die Objekte ändern sich dafür nicht.

### Tags

Ob ein Angriff ein Ziel trifft, entscheidet nur `can_hit()` über Mengen von Tags, nie eine Typprüfung. Neue Fraktionen, Zustände oder Immunitäten ändern Tags, nicht die Trefferprüfung.

- Der Träger entscheidet, wen er treffen will (`target_tags`, nur Fraktionen), die Waffe, welche Ebenen sie erreicht (`reach`) und welche Angriffsart sie ist (`tags`). Projektile übernehmen alles von Waffe und Träger.
- Die Ebene eines Ziels steht im Attribut `flying` (`True` oder `False`). `can_hit()` prüft Fraktion (`target_tags` gegen `tags`) und Ebene (`reach` gegen `flying`) getrennt. Bodeneffekte haben `reach` `{"grounded"}` und treffen deshalb nichts Fliegendes.
- Standard-Vokabular:
  - Fraktionen (in `tags` und `target_tags`): `player`, `enemy`, `hazard`, `destructible`
  - Ebenen (in `reach`): `grounded`, `flying`
  - Angriffsarten (in `tags` der Waffe): `melee`, `ranged`

### Trefferablauf

Erkennen, Reaktion und Wirkung sind getrennt: Erkannt wird nur zentral in `check_hits()`. Was danach mit dem Angriff passiert, entscheidet das Projektil in `on_hit()`. Was am Ziel passiert (Schaden, Unverwundbarkeit, Unsterblichkeit, später Schild und Resistenzen), entscheidet die Regel `take_damage()` in `combat.py` anhand der Attribute des Ziels; das Ziel liefert nur die Werte. Schaden hängt nicht am Projektil: Zonen und Effekte rufen dieselbe Funktion auf.

## Formen und Darstellung

- **Die Form ist die Hitbox.** Keine getrennten Hit-, Hurt- oder Pushboxen. Formen kennen keine Position und drehen sich nicht; einzige Ausnahme ist der Spieler, dessen Hitbox ein Kreis ist.
- **Logik und Darstellung getrennt:** Spiellogik rechnet in Weltkoordinaten, nur `draw()` kennt den Kamera-Offset und entscheidet über das Aussehen.
- **Gefüllte Formen statt Linien:** Alles Sichtbare entsteht aus übereinanderliegenden gefüllten Formen.
- **Geglättet und vorgerendert:** Spieler, Gegner und Projektile werden geglättet gezeichnet, das Hintergrundraster pixelgenau; Bilder, die sich nicht jeden Frame ändern, werden einmal vorgerendert und zwischengespeichert.

## Farbkonzept

- Angriffe von Gegnern sind warm, Angriffe des Spielers kühl. Waffen nennen einen Projektilstil der eigenen Seite, keine eigenen Farben.
- Bei allem, was getroffen werden kann, ist der Rand deutlich heller als der Kern, damit der Trefferblitz (Farbtausch) sichtbar ist.
- **Effektbudget:** Je spielrelevanter ein Effekt, desto auffälliger darf er sein: angekündigte Angriffe und Treffer am Spieler oben, Treffer an Gegnern darunter, Kosmetik (Mündung, Schweif) unten und dezent.
