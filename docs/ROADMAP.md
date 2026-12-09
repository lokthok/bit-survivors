# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Aktuell: Testraum

- [ ] Testraum (Shooting Range): eigene Map mit Gegnern auf festen Bahnen, z. B. hoch und runter, um Projektilverhalten wie die Drehrate sichtbar zu prüfen
  - Steht: Map `test_range` (über `START_MAP` in `config.py` wählbar), kein Spawner ohne Gegnerliste, Gegner an festen Zellen über `place_enemies` mit `changed` pro Platzierung, KI `idle`, `Map.cell_center()`, unsterbliche Gegner (`immortal`)
  - [ ] Gegner, die nach dem Tod an derselben Stelle neu erscheinen
  - [ ] KI, die im Kreis oder auf einer Bahn hin und her läuft
  - [ ] Absicherung: `Ranger` ohne Waffe stürzt ab (liest `weapons[0].range`)
  - [ ] Bereiche im Testraum: eine Schießecke mit Zielen in Abstand zueinander; ein Ausweichbereich, in dem Angreifer mit verschiedenen Waffen zugeschaltet werden können
  - [ ] Dummy-Zeichen: Gegner im Testraum tragen mittig das schwarz-gelbe Crashtest-Symbol (Kreis in vier Vierteln)
  - [ ] Schadenszahlen: Treffer zeigen den Schaden als Zahl am Ziel
  - [ ] Werte im laufenden Spiel ändern (Tasten im Testraum oder Debug-Modus): z. B. Anzahl der Geschosse, Schaden, Geschwindigkeit, Drehrate der Spielerwaffe erhöhen und verringern, ohne Neustart
