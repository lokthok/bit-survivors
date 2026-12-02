# Waffen

## Aktueller Stand

`Weapon` (`game/weapons/weapon.py`) hält Besitzer, Abklingzeit, Timer, Schaden, Reichweite, Projektilanzahl und die Gruppe der Ziele als Instanzattribute. Besitzer und Ziele sind Referenzen: Die Waffe braucht vom Besitzer nur `position` und kennt seinen Typ nicht, deshalb kann später auch ein Gegner oder ein Turret dieselbe Klasse nutzen. `update(dt)` zählt den Timer herunter und feuert nach Ablauf ein `Bullet` auf den nächsten Gegner in Reichweite.

Die Standardwaffe ist die Rifle: eine `Weapon` mit den Werten `RIFLE_*` aus `settings.py`, keine eigene Klasse, weil sie sich nur in Werten unterscheidet. Sie wird in `run_game()` erzeugt und mit `player.weapons.append(weapon)` übergeben. `Player.update()` ruft jeden Frame bei jeder Waffe in `self.weapons` `update(dt)` auf.

`Bullet` (`game/weapons/bullet.py`) verfolgt sein Ziel, solange es lebt, fliegt nach dessen Tod zur letzten bekannten Position und verschwindet dort. Schaden und Projektilanzahl sind angelegt, werden aber noch nicht genutzt: Ein Treffer entfernt Gegner und Projektil sofort, und es wird immer nur ein Ziel beschossen. Eine Basisklasse `Projectile` kommt mit der zweiten Variante (`Wave` für den Angriff des Bits).

## Grundprinzip

Waffen feuern automatisch. Der Spieler steuert nur die Bewegung.

Aufbau in drei Ebenen:

1. **Basisklasse `Weapon`:** Intervall, Timer, Schaden, Reichweite, Projektilanzahl. Der Spieler hält eine Liste von Waffen und ruft bei jeder jeden Frame dieselbe Methode auf, ohne den konkreten Typ zu kennen.
2. **Mechaniktypen:** legen fest, *wie* eine Waffe wirkt.
3. **Varianten:** erben von einem Mechaniktyp und ändern Werte und Aussehen.

Waffe und Projektil sind getrennt: Die Waffe entscheidet, wann und wohin gefeuert wird; das Projektil bewegt sich und trifft.

## Mechaniktypen

| Typ | Verhalten |
|---|---|
| Zielsuchend | Feuert im Intervall auf die nächsten Gegner, ein Projektil pro Ziel. Standardwaffe, heute die Rifle mit `Bullet` als Projektil. |
| Orbit | Projektile kreisen in einem Muster um den Spieler. |
| Richtung | Feuert in die zuletzt gelaufene Richtung (Blickrichtung des Spielers). |
| Aura | Bereich um den Spieler, der regelmäßig Schaden verursacht oder Effekte auslöst. |
| Kettenblitz | Springt von Gegner zu Gegner. Direktschaden und Schaden über Zeit sind in derselben Waffe kombinierbar. |
| Zufallsziel | Trifft einen zufälligen Gegner auf dem Bildschirm. |
| Fallen | Hinterlässt beim Laufen oder Stehen Objekte mit Hitbox, die bei Kontakt mit Gegnern wirken. |

## Ideen: Waffen im Datenthema

Passend zu den Gegnern als kaputte Daten:

- **Antivirus-Scan:** Aura um den Spieler.
- **Garbage Collector:** zieht Beute in der Nähe ein.
- **Debugger:** verlangsamt Gegner (Statuseffekt).
- **`kill -9`:** Einzelschuss mit hohem Schaden.

## Zielauswahl

Die Standardwaffe zielt auf die nächsten Gegner. Dafür werden die Gegner in Reichweite nach Abstand sortiert und die ersten `n` anvisiert, `n` ist die Projektilanzahl der Waffe. Ein zusätzliches Projektil trifft so das nächste weitere Ziel statt zweimal dasselbe. Gibt es weniger Ziele als Projektile, liefert der Slice einfach alle vorhandenen. Die Auswahl des Ziels ist eine eigene Regel, damit Waffen und Minions sie austauschen können.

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

## Ausrüstung und Verkabelung

Waffen sind Module, die in Slots am Charakter stecken. Sie werden zwischen den Runs aus gefundener Ausrüstung zusammengestellt, nicht während eines Runs gefunden und hochgestuft.

- Module werden auf einer Platine verkabelt. Trigger verbinden Ereignisse mit Wirkungen, z. B. „Gegner durch Feuerball getötet → 5 Feuerbälle ab dessen Position“ (Vorbild: Path of Exile, reduziert).
- Werte wie Feuerrate, Schaden oder Projektilanzahl sind Grundwerte, die über Modifikatoren aus Ausrüstung, Modulschaden und Meta-Progression verändert werden.
- Bei Treffern kann ein Modul beschädigt werden und arbeitet dann für den Rest des Runs schwächer.

Details: [concept.md](concept.md).
