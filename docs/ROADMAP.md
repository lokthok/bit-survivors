# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Aktuell: Tastenbelegung über Aktionen

- [ ] Eingabe nach dem Command-Muster (Nystrom, „Game Programming Patterns“, Kapitel „Command“): Eine Taste löst nicht direkt Code aus, sondern wird auf eine benannte Aktion abgebildet; die Aktion wird an anderer Stelle ausgeführt. Kein Code außer `systems/input.py` kennt eine Taste
  - [x] Belegung als Daten: `game/data/input_data.py`, ein Dictionary Aktion → Taste (`weapon_toggle` T, `repair_cycle` F, Bewegen W A S D; vorher E und Q)
  - [ ] Einmal gedrückte Tasten in Aktionsnamen übersetzen (`game/systems/input.py`)
  - [ ] Aktionen ausführen über ein Dictionary Aktion → Funktion (wie `EFFECTS`); `game_loop.py` fragt keine Tasten mehr ab
  - [ ] Gehaltene Tasten (Bewegung) über dieselbe Belegung; `Player.get_facing()` fragt keine Tasten mehr ab
  - Grundlage für Replays (Aufzeichnung der Aktionen pro Logikschritt), Controller und Umbelegen ohne Code

## Danach

- [ ] Gegner: Die KI bestimmt, ob, wann und wen ein Gegner angreift; heute feuern die Waffen der Gegner noch selbst, sobald ein Ziel in Reichweite ist
- [ ] Besprechung, dann Entscheidung und Umsetzung: Zustände am Spieler sichtbar machen
  - Waffenschalter: Der Bumper zeigt an, ob die Waffensysteme an oder aus sind (Farbe des Bumpers als Anzeige); dafür das Orange als Akzentfarbe des Spielers neu besprechen
  - Der freie Bereich vorne im Spieler bleibt für eine Leiste reserviert, z. B. ob der Schild aktiv ist oder sich gerade auflädt (Abklingzeit ablesbar)
