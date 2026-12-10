# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Aktuell: Event-System

- [ ] Event-System als Grundlage für alles, was auf Ereignisse im Spiel reagiert (Sound, Statistiken, Trigger der Verkabelung, Fortschrittsleiste, Kampflog)
  - [ ] Weitere Ereignisse nach den Regeln in `docs/architecture.md` (Abschnitt Ereignisse): Schuss aus `Weapon.fire()`, Erscheinen eines Gegners in `Enemy.__init__`, ablaufende Geschosse; Gegner und Spieler melden Treffer, ignorierte Treffer, Heilung, Auffüllen und Tod schon
  - [ ] Laufende Ereignisse (Bewegung, Zielen) hinter einem Schalter in `config.py`, standardmäßig aus
  - [ ] Kampflog (`game/systems/combat_log.py`) zusätzlich im Debug-Modus am Bildschirmrand anzeigen; im Terminal läuft er schon
  - Regeln bleiben in ihren Methoden, der Bus meldet nur; Sound, Statistik und Trigger kommen später als weitere Zuhörer dazu
