# Roadmap

Arbeitsliste, kein Gesetz. Die Punkte sind ein Entwurf: Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

## Aktuell: Kampf

- [ ] Tags: `tags`, `target_tags`, `immunities` an Spieler, Gegnern und Angriffs-Objekten; Prüfung, ob ein Angriff ein Ziel treffen darf (siehe [architecture.md](architecture.md))
- [ ] Basisklasse für Angriffs-Objekte (`Projectile`): Besitzer, Schaden, Tags vom Besitzer, Form als Hitbox, Lebensdauer, Menge der getroffenen Ziele
- [ ] Zentrale Trefferprüfung: erkennt Berührung, prüft die Tags, meldet den Treffer an das Angriffs-Objekt; Schaden über `take_damage(amount, source)` im Ziel
- [ ] Basisklasse `Weapon` ohne fest eingebautes `Bullet`: Besitzer, Abklingzeit, Reichweite, Schaden; Ablauf Aufladen → Auslösen → Abklingzeit
- [ ] Rifle und `Bullet` darauf umstellen
- [ ] Data-Driven Gegner: eine Klasse `Enemy`, Gegnertypen als Einträge in `ENEMY_DEFINITIONS`, KI als eigene Klasse pro `ai_type`
- [ ] Welle als erster Nahkampfangriff
- [ ] Bit als Eintrag in `ENEMY_DEFINITIONS` mit Verfolger-KI und Welle als Waffe; die Zustandsschleife in `bit.py` entfällt
- [ ] Spieler gegen Gegner: Gegner blockieren ohne Schaden, der Spieler schiebt sie langsam weg
- [ ] Treffereffekt: Gegner blinken kurz auf
- [ ] Game Over als Spielzustand statt Programmende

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
