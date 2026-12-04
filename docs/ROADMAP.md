# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

## Aktuell: Kampf

- [ ] Tags: `tags`, `target_tags`, `immunities` an Spieler, Gegnern und Projektilen; Funktion, die prüft, ob ein Angriff ein Ziel treffen darf (siehe [architecture.md](architecture.md)); `take_damage(amount, source)` überall mit derselben Signatur
- [ ] Basisklasse `Projectile`: Besitzer, Schaden, `target_tags` vom Besitzer, Form als Hitbox, Lebensdauer, Menge der getroffenen Ziele, Methode für gemeldete Treffer
- [ ] Zentrale Trefferprüfung: alle Projektile gegen alle möglichen Ziele, Tag-Regel, Meldung an das Projektil, Schaden über `take_damage(amount, source)`; ersetzt die Trefferschleife in `game_loop.py`
- [ ] `Bullet` erbt von `Projectile`
- [ ] Data-Driven Waffen: eine Klasse `Weapon` ohne fest eingebautes `Bullet`, Waffentypen als Einträge in `WEAPON_DEFINITIONS`; Ablauf Aufladen → Auslösen → Abklingzeit
- [ ] Rifle als Eintrag in `WEAPON_DEFINITIONS`
- [ ] Welle als Eintrag in `WEAPON_DEFINITIONS`: Projektil, das am Besitzer hängt, wächst und jedes Ziel höchstens einmal trifft
- [ ] Fernkampfwaffe für das Byte als Eintrag in `WEAPON_DEFINITIONS`
- [ ] Data-Driven Gegner: eine Klasse `Enemy`, Gegnertypen als Einträge in `ENEMY_DEFINITIONS`, KI als eigene Klasse pro `ai_type`
- [ ] KI-Klassen: Verfolger (Bit), Abstandhalter (Byte)
- [ ] Bit als Eintrag: Verfolger-KI, Welle; `bit.py` entfällt
- [ ] Byte als Eintrag: Abstandhalter-KI, Fernkampfwaffe, zerfällt beim Tod in Bits
- [ ] Spawner erzeugt Gegner über den Namen des Eintrags, mehrere Typen gemischt
- [ ] Spieler gegen Gegner: Gegner blockieren ohne Schaden, der Spieler schiebt sie langsam weg
- [ ] Treffereffekt: Gegner blinken kurz auf

## Später (grob, Reihenfolge offen)

- Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps
- Event-System
- Werte und Modifikatoren
- Ausrüstung, Inventar, Lager
- Weitere Waffen
- Verkabelung und Trigger
- Weitere Gegner
- Level aus Räumen
- Währung, Tresor, Händler
- Schild und Modulschaden
- Fortbewegung (Antriebe, Mobilitätsmodul)
- Minions
- Menüs und Meta-Progression
