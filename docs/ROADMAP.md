# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

Grundsatz Effektbudget: Effekte haben eine Rangfolge. Oben steht, was spielrelevant ist (angekündigte Angriffe, Treffer am Spieler), darunter Treffer an Gegnern, unten Kosmetik (Mündung, Schweif). Je weiter unten, desto dezenter; viele einzeln gute Effekte ergeben zusammen sonst nur Matsch.

## Aktuell: Kampf

- [ ] Mündungseffekt, Rest
  - [ ] Druckwelle auf die Kugel statt auf das Ziel ausrichten (die lenkende Kugel weicht von der Linie Träger–Ziel ab)
  - [ ] Art des Effekts in der Voreinstellung (`type`), ein Dictionary ordnet sie der Klasse zu, wie bei `PROJECTILES`; `ANIMATION_DEFINITIONS` enthält jetzt Partikel-, Blast-, Gather- und Trail-Voreinstellungen
- [ ] Gerichtete Projektile (z. B. Raketen) zeigen in Flugrichtung; das gedrehte Bild kommt aus einem Zwischenspeicher in festen Winkelschritten statt jeden Frame neu. Erst nötig, wenn es ein nicht rundes Projektil gibt
- [ ] Prüfen, ob noch etwas mit Linien statt mit gestapelten Formen gezeichnet wird (Grundsatz „Gestalten mit Formen“ in `docs/architecture.md`); Gegner und Spieler nutzen ihn schon
- [ ] `soften()` aus `projectile.py` als gemeinsames Werkzeug nach `systems/`, `Blast` und `Haze` benutzen es dann auch
- [ ] Spieler dreht sich sichtbar weich statt in 8 harten Schritten: eigene Blickrichtung fürs Zeichnen, die mit fester Drehgeschwindigkeit der Bewegungsrichtung folgt; Steuerung und Bewegung bleiben unverändert
- [ ] `lifetime` und `age` von `Bullet` und `Wave` nach `Projectile` verschieben, beide nutzen dieselbe Alterung

## Später (grob, Reihenfolge offen)

- Hitstop: das ganze Spiel hält für Sekundenbruchteile an, nur bei besonderen Momenten (erfolgreiches Parieren, Tod eines Bosses), nicht bei normalen Treffern
- Weitere Lenkgrenzen für `Bullet`, als zusätzliche Bedingungen für `homing = False`, sobald ein Gegner sie braucht: Drehbudget in Grad (`projectile_turn_limit`), Aufhören, sobald das Ziel hinter der Kugel liegt (Winkel über 90°)
- Vorhalten: Waffe zielt beim Abschuss dorthin, wo das Ziel sein wird; nutzt `GameObject.velocity`; für Bosse und besondere Gegner
- Weitere Effekte für `on_death` und andere Ereignisse: Mine, Explosion, Projektile in alle Richtungen
- Schadensmodell: Gegner zeigen ihren Zustand in Stufen (z. B. voll, ab 1/3 Schaden erste Risse, ab 2/3 abgebrochene Ecken und bröckelige Kanten); ein vorgerendertes Bild pro Typ und Stufe. Gegner können auch angeschlagen spawnen, mit weniger als vollen Lebenspunkten
- Einschlagwinkel: Splitter um die an der getroffenen Kante gespiegelte Flugrichtung (Normale aus `collide()`); flacher Treffer gleitet nach hinten weg, senkrechter prallt zurück und streut zu beiden Seiten. Haken: Schnelle Kugeln stecken beim Erkennen schon im Gegner, die kürzeste Schiebung zeigt dann manchmal durch die falsche Kante; die Kante deshalb über die Position im vorigen Frame bestimmen
- Farbkonzept, Rest: Gegner und Level gedämpft; Form und Farbe von Bit und Byte festlegen; Elementfarben für Spielerangriffe (z. B. Gift grün) im Rahmen von warm gegen kühl; eventuell umschaltbarer Farbsatz bei Farbsehschwäche. Grundlagen stehen in `docs/architecture.md`, „Farbkonzept“
- Testraum (Shooting Range): eigene Map mit Gegnern auf festen Bahnen, z. B. hoch und runter, um Projektilverhalten wie die Drehrate sichtbar zu prüfen
- Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps
- Event-System; darauf aufbauend Sound: Ereignisse (Treffer, Tod, Abschuss, Einschlag) lösen Soundeffekte aus
  - Soundeffekte prozedural selbst erzeugt: Wellenform (Rechteck, Sägezahn, Rauschen), Hüllkurve und Tonhöhenverlauf mit `numpy`, abgespielt über `pygame.mixer.Sound`; die Parameter stehen als Einträge in `game/data/` wie Waffen und Animationen. Jeder Sound ist dadurch eigen und kostenlos
  - Musik: vorhandene KI-Prototypen selbst bearbeiten, auf Taktgrenzen schneiden (ein Takt in 4/4 = 4 × 60 / BPM Sekunden), in Intro und Loop-Teil trennen, eigene Spuren ergänzen; reine KI-Ausgabe ist nicht urheberrechtlich geschützt, erst die eigene Bearbeitung. Später eventuell einfache Chiptune-Spuren prozedural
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
