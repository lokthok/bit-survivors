# Waffen

## Aktueller Stand

`Shot` (`game/weapons/shot.py`) ist ein Projektil, das geradeaus fliegt. Der Spieler feuert es manuell in Blickrichtung ab, mit einem Cooldown (`PLAYER_SHOOT_COOLDOWN_SECONDS`).

## Grundprinzip

Waffen feuern automatisch. Der Spieler steuert nur die Bewegung.

Aufbau in drei Ebenen:

1. **Basisklasse `Weapon`:** Intervall, Schaden, Stufe, Timer. Gehört zum Spieler und wird jeden Frame aktualisiert.
2. **Mechaniktypen:** legen fest, *wie* eine Waffe wirkt.
3. **Varianten:** erben von einem Mechaniktyp und ändern Werte und Aussehen.

Waffe und Projektil sind getrennt: Die Waffe entscheidet, wann und wohin gefeuert wird; das Projektil bewegt sich und trifft.

## Mechaniktypen

| Typ | Verhalten |
|---|---|
| Zielsuchend | Feuert im Intervall auf den nächsten Gegner. Standardwaffe, entsteht aus dem heutigen `Shot`. |
| Orbit | Projektile kreisen in einem Muster um den Spieler. |
| Richtung | Feuert in die zuletzt gelaufene Richtung (Blickrichtung des Spielers). |
| Aura | Bereich um den Spieler, der regelmäßig Schaden verursacht oder Effekte auslöst. |
| Kettenblitz | Springt von Gegner zu Gegner. Direktschaden und Schaden über Zeit sind in derselben Waffe kombinierbar. |
| Zufallsziel | Trifft einen zufälligen Gegner auf dem Bildschirm. |
| Fallen | Hinterlässt beim Laufen oder Stehen Objekte mit Hitbox, die bei Kontakt mit Gegnern wirken. |

## Ideen: Waffen im Datenthema

Passend zu den Gegnern als kaputte Daten:

- **Antivirus-Scan:** Aura um den Spieler.
- **Garbage Collector:** zieht XP-Items ein.
- **Debugger:** verlangsamt Gegner (Statuseffekt).
- **`kill -9`:** Einzelschuss mit hohem Schaden.

## Zielauswahl

Die Standardwaffe zielt auf den nächsten Gegner. Die Auswahl des Ziels ist eine eigene Regel, damit Waffen und Minions sie austauschen können.

Ideen für weitere Regeln:

- nächster Gegner (Standard)
- Gegner mit den meisten Lebenspunkten
- schnellster Gegner
- Gegner mit den wenigsten Lebenspunkten
- bereits verletzter Gegner, davon der mit den wenigsten Lebenspunkten
- Fernkämpfer zuerst
- Bosse zuerst
- stationäre Ziele zuerst (z. B. Geschütze, die nicht laufen können)

Eine Waffe kann eine Regel fest mitbringen, etwa eine Waffe, die Fernkämpfer priorisiert.

## Statuseffekte

Effekte wie Schaden über Zeit sind ein eigenes System, das jede Waffe nutzen kann. Ein Effekt hängt am getroffenen Gegner und wird jeden Frame mit `dt` aktualisiert, bis er abläuft.

## Minions

Minions sind Waffen mit eigener Bewegung.

- **Begleiter:** bleibt in einem Radius um den Spieler und läuft hinterher, sobald der Spieler den Radius verlässt. Ohne Gegner bewegt er sich leicht eigenständig. Sind Gegner in Sichtweite, läuft er hin und greift im Nahkampf an oder feuert auf sie.
- **Unterstützer:** bleibt direkt beim Spieler und greift dasselbe Ziel an wie der Spieler oder eine bestimmte Waffe.

### Ideen: steuerbarer Begleiter

- Ein eigener Begleiter, der immer dabei ist, etwa bei einer Jägerklasse (mehrere Charaktere sind laut Roadmap vorerst ausgeklammert).
- Modi, umschaltbar per Hotkey:
  - **Bewachen:** bleibt beim Spieler und greift das nächste Ziel an.
  - **Streifen:** bewegt sich frei über die Karte.
- Priorität einstellbar, mit denselben Regeln wie bei der Zielauswahl der Waffen (wenigste Lebenspunkte, verletzte Gegner, Fernkämpfer, Bosse, stationäre Ziele).
- Minions allgemein können eine Zielregel mitbringen, z. B. Minions, die Fernkämpfer priorisieren.

## Gegenstände und Fusion

Der Build entsteht nach dem Vorbild von Vampire Survivors aus gefundenen Gegenständen:

- Waffen und Gegenstände haben Stufen bis zu einer Maximalstufe.
- Bestimmte Kombinationen auf Maximalstufe fusionieren zu einer neuen Waffe.
- Dauerhafte Stat-Verbesserungen kommen aus der Meta-Progression zwischen den Runs, nicht aus zufälligen Boni während eines Runs.
