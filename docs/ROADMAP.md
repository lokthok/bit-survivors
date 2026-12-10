# Roadmap

Arbeitsliste für den aktuellen Plan, kein Gesetz. Alles Spätere steht im Backlog der Gesamtdokumentation außerhalb des Repos und kommt erst hierher, wenn es drankommt. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits. Punkte, die nicht erledigt, sondern gestrichen oder umformuliert werden, kommen vorher in die Gesamtdokumentation (außerhalb des Repos), damit keine Idee verloren geht.

## Aktuell: Event-System

- [ ] Event-System als Grundlage für alles, was auf Ereignisse im Spiel reagiert (Sound, Statistiken, Trigger der Verkabelung, Fortschrittsleiste, Kampflog)
  - [ ] Event Queue in `game/systems/events.py`: `add_subscriber(typ, funktion)` meldet eine Funktion für einen Typ an, `add_event(typ, daten)` hängt eine Meldung als `(typ, daten)` an die Warteschlange an, `process()` arbeitet sie ab; Aufruf einmal pro Logikschritt direkt nach `check_hits()`; Meldungen, die beim Abarbeiten entstehen, kommen in den nächsten Schritt
  - [ ] Erste Ereignisse, gemeldet aus den Methoden mit den Regeln: Treffer aus `take_damage()` (Ziel, Schaden, Quelle, verbleibendes Leben), Tod aus `die()`, Auffüllen bei unsterblichen Gegnern, Schuss aus `Weapon.fire()`
  - [ ] Erster Zuhörer: Kampflog, zeigt im Debug-Modus die letzten Meldungen am Bildschirmrand
  - Regeln bleiben in ihren Methoden, der Bus meldet nur; Sound, Statistik und Trigger kommen später als weitere Zuhörer dazu
