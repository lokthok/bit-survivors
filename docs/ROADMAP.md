# Roadmap

Arbeitsliste, kein Gesetz. Vor jedem Schritt wird geprüft, ob er so noch sinnvoll ist, und die Liste wird angepasst. Erledigte Punkte werden gelöscht, der Verlauf steht in den Commits.

Grundsatz: Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall.

## Aktuell: Kampf

- [ ] `Bullet` mit Drehrate (`projectile_turn_rate` im Eintrag der Waffe, Grad pro Sekunde): eigener Richtungsvektor `direction`, zeigt beim Abschuss zum Ziel und dreht sich pro Frame höchstens um Drehrate × `dt` zum Ziel; 0 fliegt gerade, ein hoher Wert verfolgt. Verschwindet bei Kollision oder am Ende seiner Lebensdauer (`projectile_lifetime`), nicht mehr am Zielpunkt
- [ ] Fernkampfwaffe für das Byte als eigener Eintrag in `WEAPON_DEFINITIONS`: Variante der Rifle mit Drehrate 0 und Aufladezeit, damit der Angriff angekündigt und ausweichbar ist; die Rifle des Spielers bleibt unverändert
- [ ] Byte als Eintrag in `ENEMY_DEFINITIONS`: Abstandhalter-KI (neue Klasse in `ai.py`), Fernkampfwaffe
- [ ] Effekte beim Tod: `on_death` im Eintrag des Gegners, eine Liste von Effekten, ausgeführt in `Enemy.die()`; erster Effekt: Gegner erzeugen (Byte → zufällig 1–3 Bits an seiner Position, leicht versetzt). Später weitere Effekte wie Minen, Explosion, Projektile in alle Richtungen
- [ ] Treffereffekt: Gegner werden bei einem Treffer kurz weiß überzeichnet, 80 % Deckkraft
- [ ] Todesanimation: Gegner zerbröseln in kleine Brocken ihrer Farbe, die kurz auseinanderfliegen, nach oben wegtreiben, durchsichtig werden und verschwinden; eigenes Objekt `Animation` ohne Hitbox, Werte pro Gegnertyp in `data/`
- [ ] Kugel der Rifle mit Füllung und Rand statt einfarbig (`projectile_border_color` im Eintrag der Waffe)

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
- Parieren: eigene Taste, wirkt nur auf als parierbar markierte Projektile und fängt deren Schaden ab; Zurückwerfen zum Angreifer als Erweiterung
- Minions
- Menüs und Meta-Progression
