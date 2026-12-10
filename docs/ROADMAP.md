# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Als Nächstes (Reihenfolge noch abzustimmen)

- [ ] Kampfregeln an einer Stelle: Schaden, Heilung, Unsterblichkeit, Unverwundbarkeit und Tod als Funktionen in `game/systems/combat.py`, die über Attribute arbeiten statt als Methoden in jeder Klasse. Die Meldungen `hit`, `hit_ignored`, `healed`, `refilled` und `died` stehen dann dort an einer Stelle. Was heute je Klasse verschieden ist, wird zu Daten (z. B. Trefferblitz als Attribut, Game over als Effekt in `on_death`). Danach `docs/architecture.md`, Abschnitt Trefferablauf, anpassen
- [ ] Waffenschalter: Der Spieler schaltet seine Waffensysteme ein und aus
- [ ] Gegner: Die KI bestimmt, ob, wann und wen ein Gegner angreift; heute feuern die Waffen der Gegner noch selbst, sobald ein Ziel in Reichweite ist
