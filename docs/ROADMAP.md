# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

## Aktuell: Kampf

- [ ] Fernkampfwaffe für das Byte als Eintrag in `WEAPON_DEFINITIONS`
- [ ] Byte als Eintrag: Abstandhalter-KI (neue Klasse in `ai.py`), Fernkampfwaffe, zerfällt beim Tod in Bits
- [ ] Spieler gegen Gegner: Gegner blockieren ohne Schaden, der Spieler schiebt sie mit halber Geschwindigkeit weg (über `get_push`)
- [ ] Treffereffekt: Gegner blinken kurz auf

## Später (grob, Reihenfolge offen)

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
- Minions
- Menüs und Meta-Progression
