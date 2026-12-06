# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

## Aktuell: Kampf

- [ ] Effekte beim Tod: `on_death` im Eintrag des Gegners, eine Liste von Effekten, ausgeführt in `Enemy.die()`; erster Effekt: Gegner erzeugen (Byte → zufällig 1–3 Bits an seiner Position, leicht versetzt). Später weitere Effekte wie Minen, Explosion, Projektile in alle Richtungen
- [ ] Treffereffekt: Gegner werden bei einem Treffer kurz weiß überzeichnet, 80 % Deckkraft
- [ ] Todesanimation: Gegner zerbröseln in kleine Brocken ihrer Farbe, die kurz auseinanderfliegen, nach oben wegtreiben, durchsichtig werden und verschwinden; eigenes Objekt `Animation` ohne Hitbox, Werte pro Gegnertyp in `data/`
- [ ] Projektile, deren Lebensdauer abläuft, zerfallen sichtbar (Animation über dasselbe Objekt `Animation`), damit das Verschwinden nicht wie ein Treffer oder Bug aussieht
- [ ] Einschlag: Beim Treffer fliegen an der Trefferstelle kurz Splitter entgegen der Flugrichtung der Kugel (`-direction`) weg; ebenfalls über `Animation`, Werte im Eintrag der Waffe
- [ ] Mündungseffekt: kleiner Grafikeffekt am Schützen beim Abschuss, über `Animation`
- [ ] Schweif: Kugeln ziehen beim Fliegen einen kurzen, ausblendenden Schweif hinter sich her
- [ ] Projektile wie Gegner geglättet und einmal pro Typ vorgerendert; gerichtete Projektile (z. B. Raketen) zeigen in Flugrichtung, das gedrehte Bild kommt aus einem Zwischenspeicher in festen Winkelschritten statt jeden Frame neu
- [ ] Rand für alle Formen: zwei gefüllte Formen übereinander, außen die Randfarbe, innen die Füllung, nach innen um die Randbreite verkleinert (nicht skaliert, sonst wird der Rand beim Rechteck ungleich); zuerst für Projektile (`projectile_border_color`, `projectile_border_width` im Eintrag der Waffe)
- [ ] `lifetime` und `age` von `Bullet` und `Wave` nach `Projectile` verschieben, beide nutzen dieselbe Alterung

## Später (grob, Reihenfolge offen)

- Beschädigter Look für Gegner: Risse, abgebrochene Ecken, bröckelige Kanten, Teil des vorgerenderten Bildes
- Farbkonzept: Gegner und Level gedämpft, kräftige Farben für Spieler und Projektile; Gegnerprojektile in einer festen Farbe; Form und Farbe von Bit und Byte festlegen
- Testraum (Shooting Range): eigene Map mit Gegnern auf festen Bahnen, z. B. hoch und runter, um Projektilverhalten wie die Drehrate sichtbar zu prüfen
- Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps
- Event-System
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
