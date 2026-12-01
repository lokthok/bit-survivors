# Bit Survivors – Roadmap

Sortiert nach Abhängigkeiten: Jeder Meilenstein baut auf den vorherigen auf.

## 1. Grundgerüst Survivors

- [x] Fenster auf 1920×1080 vergrößern
- [x] Spieler bewegt sich in alle Richtungen (WASD), keine Rotation mehr
- [x] Letzte Bewegungsrichtung als Blickrichtung speichern (für Richtungswaffen)
- [x] Kamera zentriert auf den Spieler: Trennung von Welt- und Bildschirmkoordinaten
- [x] Spielfeld größer als das Fenster, mit festen Grenzen, die der Spieler nicht verlassen kann
- [x] Hintergrund: Raster aus Zeichen (`-`, `+`, `|`), stark ausgegraut, bewegt sich mit der Welt, damit Bewegung sichtbar wird
- [x] Standardgegner laufen auf den Spieler zu, deutlich langsamer als die Asteroiden
- [x] Standardwaffe (heutiger Shot) feuert automatisch im eigenen Intervall auf den nächsten Gegner; manuelles Schießen entfällt

## 2. Kampf und Lebenspunkte

- [ ] Lebenspunkte für Spieler und Gegner
- [ ] Schadenssystem: jede Waffe verursacht Schaden, Gegner verursachen Kontaktschaden
- [ ] Unverwundbarkeits-Cooldown für den Spieler nach einem Treffer
- [ ] Treffereffekt: Gegner blinken kurz auf, wenn sie Schaden nehmen
- [ ] Game Over als Spielzustand statt Programmende

## 3. HUD

- [ ] Zeitanzeige
- [ ] Kill-Zähler
- [ ] Lebensanzeige
- [ ] XP-Leiste

## 4. Erfahrung und Level-up

- [ ] Jeder getötete Gegner lässt ein XP-Item fallen
- [ ] Sammelradius um den Spieler
- [ ] Level-up mit Auswahl

## 5. Waffensystem

Basisklasse `Weapon`, darauf Mechaniktypen, davon Varianten per Vererbung.

- [ ] Basisklasse `Weapon`
- [ ] **Zielsuchend:** feuert auf den nächsten Gegner (Standardwaffe)
- [ ] **Orbit:** Projektile kreisen in einem Muster um den Spieler
- [ ] **Richtung:** feuert in die zuletzt gelaufene Richtung
- [ ] **Aura:** Bereich um den Spieler, verursacht regelmäßig Schaden oder Effekte
- [ ] **Kettenblitz:** springt von Gegner zu Gegner; Direktschaden und/oder Schaden über Zeit in derselben Waffe kombinierbar
- [ ] **Zufallsziel:** trifft einen zufälligen Gegner auf dem Bildschirm
- [ ] **Fallen:** hinterlassen beim Laufen oder Stehen Objekte mit Hitbox, die bei Kontakt wirken
- [ ] Statuseffekte (Schaden über Zeit usw.) als eigenes System, das alle Waffen nutzen können

## 6. Minions

- [ ] **Begleiter:** bleibt in einem Radius um den Spieler, läuft hinterher, sobald er den Radius verlässt, bewegt sich ohne Gegner leicht eigenständig; greift Gegner in Sichtweite an (Nahkampf oder Fernkampf)
- [ ] **Unterstützer:** bleibt direkt beim Spieler und greift dasselbe Ziel an wie der Spieler bzw. eine bestimmte Waffe

## 7. Gegnervielfalt

- [ ] Fernkämpfer: halten Abstand, folgen nur bei zu großer Distanz, greifen aus der Ferne an
- [ ] Zielverhalten der Fernkämpfer: direkt zielen oder vorhalten
- [ ] Weitere Gegnertypen

## 8. Spielverlauf und Wellen

- [ ] Spawnrate und Gegnerstärke steigen mit der Zeit
- [ ] Feste Wellen zu bestimmten Zeitpunkten, mit Ankündigung
- [ ] Wellen durch Ereignisse auslösbar: Item aufsammeln, bestimmten Bereich betreten

## 9. Gegenstände und Build

Nach dem Vorbild von Vampire Survivors: Der Build entsteht aus gefundenen Gegenständen, nicht aus zufälligen Stat-Boni.

- [ ] Gegenstände mit Stufen bis zu einer Maximalstufe
- [ ] Fusion: Gegenstände auf Maximalstufe lassen sich zu neuen Waffen kombinieren

## 10. Menüs und Meta-Progression

- [ ] Hauptmenü
- [ ] Pausemenü
- [ ] Meta-Progression: dauerhafte Stat-Verbesserungen zwischen den Runs, mit Speicherstand

## Grafik und Effekte

- [ ] Event-System für Animationen und Effekte (Treffer, Tod, Level-up)
- [ ] Grundsatzentscheidung zur Optik: reines 2D oder pseudo-isometrisch mit geometrischen Formen
- [ ] Slime-Hüpfen: Gegner federn beim Laufen leicht, Breite und Höhe ändern sich periodisch gegeneinander (gedrückt/gestreckt), dezent statt übertrieben

## Vorerst ausgeklammert

- Levelauswahl und mehrere Level
- Mehrere spielbare Charaktere mit eigenen Eigenschaften
- Web-Version über pygbag und GitHub Pages
- Mögliche Portierung nach C++ und OpenGL
