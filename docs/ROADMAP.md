# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

Grundsatz Effektbudget: Effekte haben eine Rangfolge. Oben steht, was spielrelevant ist (angekündigte Angriffe, Treffer am Spieler), darunter Treffer an Gegnern, unten Kosmetik (Mündung, Schweif). Je weiter unten, desto dezenter; viele einzeln gute Effekte ergeben zusammen sonst nur Matsch.

## Aktuell: Testraum, Event-System, Sound

- [ ] Testraum (Shooting Range): eigene Map mit Gegnern auf festen Bahnen, z. B. hoch und runter, um Projektilverhalten wie die Drehrate sichtbar zu prüfen
  - Steht: Map `test_range` (über `START_MAP` in `config.py` wählbar), kein Spawner ohne Gegnerliste, Gegner an festen Zellen über `place_enemies` mit `changed` pro Platzierung, KI `idle`, `Map.cell_center()`
  - [ ] Unsterbliche Gegner: Einstellung `immortal` in `ENEMY_DEFAULTS`, `take_damage` füllt das Leben wieder auf statt `die()` (nächster Schritt, Aufgabe 11 vorbereitet)
  - [ ] Gegner, die nach dem Tod an derselben Stelle neu erscheinen
  - [ ] KI, die im Kreis oder auf einer Bahn hin und her läuft
  - [ ] Absicherung: `Ranger` ohne Waffe stürzt ab (liest `weapons[0].range`)
  - [ ] Bereiche im Testraum: eine Schießecke mit Zielen in Abstand zueinander; ein Ausweichbereich, in dem Angreifer mit verschiedenen Waffen zugeschaltet werden können
  - [ ] Dummy-Zeichen: Gegner im Testraum tragen mittig das schwarz-gelbe Crashtest-Symbol (Kreis in vier Vierteln)
  - [ ] Schadenszahlen: Treffer zeigen den Schaden als Zahl am Ziel
  - [ ] Werte im laufenden Spiel ändern (Tasten im Testraum oder Debug-Modus): z. B. Anzahl der Geschosse, Schaden, Geschwindigkeit, Drehrate der Spielerwaffe erhöhen und verringern, ohne Neustart
- [ ] Event-System; darauf aufbauend Sound: Ereignisse (Treffer, Tod, Abschuss, Einschlag) lösen Soundeffekte aus
  - [ ] Soundeffekte prozedural selbst erzeugt: Wellenform (Rechteck, Sägezahn, Rauschen), Hüllkurve und Tonhöhenverlauf mit `numpy`, abgespielt über `pygame.mixer.Sound`; die Parameter stehen als Einträge in `game/data/` wie Waffen und Animationen. Jeder Sound ist dadurch eigen und kostenlos
  - [ ] Musik: vorhandene KI-Prototypen selbst bearbeiten, auf Taktgrenzen schneiden (ein Takt in 4/4 = 4 × 60 / BPM Sekunden), in Intro und Loop-Teil trennen, eigene Spuren ergänzen; reine KI-Ausgabe ist nicht urheberrechtlich geschützt, erst die eigene Bearbeitung. Später eventuell einfache Chiptune-Spuren prozedural

## Später (grob, Reihenfolge offen)

- Maps von Hand gestalten: Boden aus Zeichen selbst zeichnen (Striche, Pipes und ähnliche Zeichen passend zur Ästhetik) statt nur zufälliges Raster; dafür die Bereiche des Testraums als erster Anwendungsfall
- Fenster frei vergrößerbar und maximierbar (unter macOS ohne in den Vollbildmodus zu wechseln)
- Hitstop: das ganze Spiel hält für Sekundenbruchteile an, nur bei besonderen Momenten (erfolgreiches Parieren, Tod eines Bosses), nicht bei normalen Treffern
- Weitere Lenkgrenzen für `Bullet`, als zusätzliche Bedingungen für `homing = False`, sobald ein Gegner sie braucht: Drehbudget in Grad (`projectile_turn_limit`), Aufhören, sobald das Ziel hinter der Kugel liegt (Winkel über 90°)
- Vorhalten: Waffe zielt beim Abschuss dorthin, wo das Ziel sein wird; nutzt `GameObject.velocity`; für Bosse und besondere Gegner
- Weitere Effekte für `on_death` und andere Ereignisse: Mine, Explosion, Projektile in alle Richtungen
- Schadensmodell: Gegner zeigen ihren Zustand in Stufen (z. B. voll, ab 1/3 Schaden erste Risse, ab 2/3 abgebrochene Ecken und bröckelige Kanten); ein vorgerendertes Bild pro Typ und Stufe. Gegner können auch angeschlagen spawnen, mit weniger als vollen Lebenspunkten
- Einschlagwinkel: Splitter um die an der getroffenen Kante gespiegelte Flugrichtung (Normale aus `collide()`); flacher Treffer gleitet nach hinten weg, senkrechter prallt zurück und streut zu beiden Seiten. Haken: Schnelle Kugeln stecken beim Erkennen schon im Gegner, die kürzeste Schiebung zeigt dann manchmal durch die falsche Kante; die Kante deshalb über die Position im vorigen Frame bestimmen
- Farbkonzept, Rest: Gegner und Level gedämpft; Form und Farbe von Bit und Byte festlegen; Elementfarben für Spielerangriffe (z. B. Gift grün) im Rahmen von warm gegen kühl; eventuell umschaltbarer Farbsatz bei Farbsehschwäche. Grundlagen stehen in `docs/architecture.md`, „Farbkonzept“
- Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps
- Werte und Modifikatoren
- Ausrüstung, Inventar, Lager
- Weitere Waffen
- Verkabelung und Trigger
- Weitere Gegner
- Level aus Räumen, Wände, Sichtlinie (Line of Sight) als eigene Prüfung bei der Zielwahl, pro Waffe abschaltbar (z. B. Aura durch Wände)
- Währung, Tresor, Händler
- Schild und Modulschaden
- Fortbewegung (Antriebe, Mobilitätsmodul)
- Parieren: eigene Taste, wirkt nur auf als parierbar markierte Projektile und fängt deren Schaden ab; Zurückwerfen zum Angreifer als Erweiterung
- Minions
- Menüs und Meta-Progression
