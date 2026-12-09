# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Aktuell: Interpolation, dann Event-System

- [ ] Interpolation beim Zeichnen: Objekte werden zwischen ihrer vorletzten und letzten Position gezeichnet, je nach Anteil des Restes im Zeitvorrat; damit läuft die Bewegung bei jeder Bildrate gleichmäßig (60, 80, 100, 144 Hz)
- [ ] Event-System als Grundlage für alles, was auf Ereignisse im Spiel reagiert: Sound, Statistiken, Trigger der Verkabelung, Fortschrittsleiste, Kampflog. Umfang und erste Schritte werden noch festgelegt.
