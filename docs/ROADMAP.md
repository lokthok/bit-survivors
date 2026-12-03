# Bit Survivors – Roadmap

Sortiert nach Abhängigkeiten: Jeder Meilenstein baut auf den vorherigen auf. Spielkonzept: [concept.md](concept.md), Architektur: [architecture.md](architecture.md).

Leitlinie: Erst eine spielbare Schleife (Map → Fortschritt → Ende), dann die Systeme, auf denen Ausrüstung und Verkabelung aufbauen, dann Inhalte und Levelaufbau.

## 1. Grundgerüst Survivors (abgeschlossen)

- [x] Fenster auf 1920×1080 vergrößern
- [x] Spieler bewegt sich in alle Richtungen (WASD), keine Rotation mehr
- [x] Letzte Bewegungsrichtung als Blickrichtung speichern (für Richtungswaffen)
- [x] Kamera zentriert auf den Spieler: Trennung von Welt- und Bildschirmkoordinaten
- [x] Spielfeld größer als das Fenster, mit festen Grenzen, die der Spieler nicht verlassen kann
- [x] Hintergrund: Raster aus Zeichen, stark ausgegraut, bewegt sich mit der Welt
- [x] Standardgegner laufen auf den Spieler zu
- [x] Standardwaffe feuert automatisch im eigenen Intervall auf den nächsten Gegner

## 2. Kampf und Lebenspunkte

- [x] `Weapon` aus `Player` herausziehen: Abklingzeit, Timer, Schaden, Reichweite, Projektilanzahl als Instanzattribute
- [x] `Player` hält eine Liste `self.weapons` und ruft bei jeder Waffe dieselbe Methode auf; die Waffe wird von außen übergeben
- [x] Zielauswahl: Gegner in Reichweite sortieren, die ersten `n` anvisieren (Mehrfachschuss)
- [x] Basisklasse `Enemy` mit Lebenspunkten, `take_damage(amount, source)` und `die()`; Tod nur über `die()`. Form als Komposition: `self.shape` aus `game/core/shapes.py`, `RectangleShape` entfällt
- [x] Lebenspunkte für den Spieler
- [x] Lebensanzeige im Sechseck des Spielers: vier Segmente an den grauen Kanten, innen rund um einen Kreis in der Mitte ausgeschnitten, alle Abstände 3 Pixel. Gefüllte Segmente nach dem Anteil `health / max_health`, der Kreis geht als letztes verloren. Testtasten H (Schaden) und J (Heilen) bei `DEBUG`
- [x] Spieler nur aus gefüllten Flächen gezeichnet, Größe über `PLAYER_RADIUS = 30` und abhängige Konstanten, eingelassener Bügel mit orangefarbener Leiste statt schwebender Richtungsanzeige
- [x] Spieler als Sechseck mit markierter Spitze vorne, Hitbox als Inkreis
- [ ] Bit-Angriff als Schleife aus Zuständen mit Timer: verfolgen → aufladen (sichtbar) → Welle mit Radius um sich → Abklingzeit → verfolgen, bis das Bit zerstört ist
- [ ] Basisklasse `Projectile` einführen, sobald mit `Wave` die zweite Variante neben `Bullet` entsteht; die Welle feuert das Bit über eine normale `Weapon` mit dem Spieler als Ziel
- [ ] Kurze Unverwundbarkeit nach einem Treffer
- [ ] Kollision Spieler gegen Gegner: Gegner blockieren, ohne Schaden zu verursachen. Der Spieler kann Gegner wegschieben, aber nur mit etwa halber Geschwindigkeit; er schiebt stärker als die Gegner ihn
- [ ] Treffereffekt: Gegner blinken kurz auf, wenn sie Schaden nehmen
- [ ] Game Over als Spielzustand statt Programmende
- [ ] Regel ab hier: Konstanten nur in `__init__` lesen, Logik nur mit Instanzattributen

## 3. Map-Abschluss und HUD

- [ ] Fortschrittsleiste statt XP: Kampfraum ist bei einer festgelegten Zahl an Kills geschafft. Für den Anfang spawnt eine feste Zahl an Gegnern (z. B. 20), die Map ist geschafft, wenn alle getötet sind
- [ ] Spielzustände: Kampf, Map geschafft, Game Over
- [ ] HUD: Fortschrittsleiste, Kill-Zähler, Zeit (die Lebensanzeige sitzt im Spieler, siehe Meilenstein 2)
- [ ] Minimaler Run: 3 Kampfmaps hintereinander, Lebenspunkte bleiben über die Maps erhalten, danach Run-Ende

## 4. Event-System

- [ ] Ereignisse als Objekte mit Typ und Daten (Gegner, Position, Quelle, Waffe, Zeit)
- [ ] Event Bus mit Anmeldung für Ereignistypen
- [ ] Warteschlange: ausgelöste Ereignisse werden im nächsten Frame verarbeitet
- [ ] Kill-Zähler, Fortschrittsleiste und Treffereffekte auf Ereignisse umstellen

## 5. Werte und Modifikatoren

- [ ] Grundwert → Modifikatoren (fest und prozentual) → Endwert
- [ ] Waffen- und Spielerwerte darauf umstellen
- [ ] Quellen für Modifikatoren als einheitliche Schnittstelle (später Ausrüstung, Modulschaden, Meta-Progression)

## 6. Ausrüstung, Inventar und Lager

- [ ] Grundcharakter als Daten (Startausrüstung). Vorerst keine Charaktere mit eigenen Sondereigenschaften: Es gibt einen Charakter, der aus Einzelteilen aufgebaut wird
- [ ] Ausrüstungsslots am Charakter, erster Slot für ein Waffenmodul
- [ ] Gegenstände mit Seltenheit und Zusatzeffekten (als Modifikatoren)
- [ ] Drops von Gegnern, Inventar im Run (nicht anlegbar)
- [ ] Run-Ende: Inventar ins Lager; Tod: Inventar verloren
- [ ] Hub-Bildschirm außerhalb des Runs: Lager und Ausrüstung verwalten
- [ ] Speicherstand für Lager und Ausrüstung

## 7. Waffensystem

Basisklasse `Weapon`, darauf Mechaniktypen, davon Varianten.

- [ ] **Zielsuchend:** feuert auf die nächsten Gegner (Standardwaffe)
- [ ] **Orbit:** Projektile kreisen in einem Muster um den Spieler
- [ ] **Richtung:** feuert in die zuletzt gelaufene Richtung
- [ ] **Aura:** Bereich um den Spieler, verursacht regelmäßig Schaden oder Effekte
- [ ] **Kettenblitz:** springt von Gegner zu Gegner; Direktschaden und/oder Schaden über Zeit kombinierbar
- [ ] **Zufallsziel:** trifft einen zufälligen Gegner auf dem Bildschirm
- [ ] **Fallen:** hinterlassen beim Laufen oder Stehen Objekte mit Hitbox, die bei Kontakt wirken
- [ ] **Laserstrahl:** erst dünne Ziellinie als Vorwarnung, dann feuert der Strahl schlagartig, wird kurz sehr breit und verschwindet. Hitbox als Kapsel (Strecke + Radius), Breite folgt der Animation
- [ ] Statuseffekte (Schaden über Zeit usw.) als eigenes System, das alle Waffen nutzen können
- [ ] Zielauswahl als austauschbare Regel (nächster, meiste Lebenspunkte, Fernkämpfer zuerst …)

## 8. Verkabelung und Trigger

- [ ] Platine mit Slots, Verknüpfungen zwischen Modulen
- [ ] Trigger = Ereignistyp + Bedingung + Wirkung, angemeldet am Event Bus
- [ ] Erste Trigger, z. B. „bei Kill“, „bei Treffer“, „bei erlittenem Schaden“
- [ ] Schutz gegen Endlosschleifen über Abklingzeiten pro Trigger (Warteschlange aus Meilenstein 4)

## 9. Gegnervielfalt

- [ ] **Byte:** liegendes Rechteck, Fernkämpfer, schießt auf den Spieler. Zerbricht beim Tod; die intakten Bits (Standard 1–3, mit Modifikatoren bis zu 8) werden weggeschleudert, wackeln kurz und verhalten sich dann wie normale Bits. Umsetzung als Zustände mit Timer: weggeschleudert → wackeln → verfolgen
- [ ] Gegnerprojektile mit dem Spieler als Ziel
- [ ] Gegner mit Rollen und angekündigten Angriffen, steigende Schwierigkeit der Ankündigungen
- [ ] Kontaktschaden als optionale Eigenschaft (z. B. brennende Gegner)
- [ ] Weitere Fernkämpfer: halten Abstand, folgen nur bei zu großer Distanz, zielen direkt oder mit Vorhalt
- [ ] **Virus:** springt auf andere Gegner über, eskaliert ohne Unterbrechung
- [ ] Zusammenstellungen: Gegner, die blockieren und ablenken, Angriffe von zwei Seiten
- [ ] Konter-Gegner gegen Nahkampf bzw. Fernkampf
- [ ] **Getarnte Gegner:** fügen sich in die Wandstruktur des Levelthemas ein und springen den Spieler an, wenn er nahe kommt
- [ ] **Mimik:** Truhe, die sich beim Öffnen als Gegner entpuppt
- [ ] Räumliches Raster (Broad Phase), falls die Gegnerzahlen es erfordern
- [ ] FPS-Anzeige im Debug-Modus und Stresstest mit vielen Gegnern, sobald Performance ein Thema wird

## 10. Level und Räume

- [ ] Entscheidung zur Darstellung: Knotenkarte, auf der man den nächsten Raum wählt (Vorbild: Slay the Spire), oder Räume mit Türen und Minimap (Vorbild: The Binding of Isaac). Die Struktur ist in beiden Fällen ein Graph aus Räumen. Für die Karte spricht die Planung mit Überblick, für die Räume der Wegfall eines eigenen Kartenbildschirms. Ohne Karte braucht es Türen, die anzeigen, was dahinter liegt, und eine Schnellreise zu besuchten Räumen
- [ ] Level als Graph aus Räumen mit Abzweigungen, Hauptweg zum Boss immer offen
- [ ] Nebel des Krieges
- [ ] Raumtypen: Kampf, Rast (heilen)
- [ ] Optionale Räume markiert, Zugang über Schlüsselkarten
- [ ] Besuchte Räume bleiben begehbar. Damit das Zurücklaufen keine tote Zeit wird: über die Karte bzw. Minimap einen besuchten Raum anklicken und direkt dorthin teleportieren, oder der Charakter fährt automatisch und stark beschleunigt (z. B. 10-fach) dorthin
- [ ] Boss als Hauptausgang mit eigener Beute, erster Boss
- [ ] Levelthemen mit eigener Struktur für Ränder und Wände
- [ ] **Kameras:** drehen sich hin und her und haben einen Sichtkegel. Sehen sie den Spieler, alarmieren sie Gegner in der Nähe
- [ ] **Geschütze mit Sichtkegel:** fährt der Spieler in den Kegel, ertönt ein Warnton und das Geschütz schießt. Man kann es zerstören oder den Kegel umfahren, um gar nicht erst entdeckt zu werden
- [ ] **Hacken:** Kameras und Geschütze übernehmen statt zerstören

## 11. Währung, Tresor und Händler

- [ ] Währung nur im Run
- [ ] Tresor-Marke als zufälliger Drop, verfällt am Run-Ende
- [ ] Tresorraum: ein Gegenstand gegen Marke und Währung ins Lager
- [ ] Händlerraum, verkauft u. a. Marken und Schlüsselkarten
- [ ] Gegenstand mit Startbetrag für den nächsten Run
- [ ] Seltener Nebenausgang
- [ ] Sonderereignisse: besondere Schatzkisten, fliehende Beutegegner

## 12. Schild, Modulschaden und Reparatur

- [ ] Schild: ein Treffer, Wiederaufladen nach Zeit ohne Treffer
- [ ] Modulschaden als Chance bei echten Treffern, wirkt als Modifikator für den Rest des Runs
- [ ] Rastplatz: heilen oder reparieren

## 13. Fortbewegung

- [ ] Antrieb als Ausrüstung (Strategy-Klassen): Beine, Räder, Ketten mit Panzersteuerung, Schweben mit Trägheit
- [ ] Fester Slot für das Mobilitätsmodul: Dash, Teleport, Geschwindigkeitsschub, Ansturm, Enterhaken, Heranziehen
- [ ] Kompatibilität zwischen Antrieb und Mobilitätsmodul

## 14. Sicherer Slot und Fragmente

- [ ] Sicherer Inventarplatz: beim Tod bleiben Fragmente nach Seltenheit
- [ ] Herstellen der Basisversion aus Fragmenten

## 15. Minions

- [ ] **Begleiter:** bleibt in einem Radius um den Spieler, folgt ihm, greift Gegner in Sichtweite an (Nahkampf oder Fernkampf)
- [ ] **Unterstützer:** bleibt beim Spieler und greift dasselbe Ziel an wie der Spieler bzw. eine bestimmte Waffe
- [ ] Begleiter als Ausweichlösung gegen Konter-Gegner

## 16. Weitere Raumtypen

- [ ] Überlebensraum: Fortschritt über Zeit
- [ ] Fallenraum: nur ausweichen, Treffer verlängern den Timer
- [ ] Erkundbare Maps mit Levelgenerator, vorab platzierten Gegnern und Ausgang
- [ ] Puzzleräume und Minigame-Räume
- [ ] Schleichraum: Sicherheitssysteme mit Sichtkegeln umgehen, zerstören oder hacken
- [ ] Zerfallsraum: der Raum zerlegt sich laufend, der Spieler muss flüchten

## 17. Menüs und Meta-Progression

- [ ] Hauptmenü, Pausemenü
- [ ] Meta-Progression außer Ausrüstung (noch offen)

## Grafik und Effekte

- [ ] Animationen und Effekte (Treffer, Tod, Ankündigungen) über das Event-System
- [ ] Grundsatzentscheidung zur Optik: reines 2D oder pseudo-isometrisch mit geometrischen Formen
- [ ] Slime-Hüpfen: Gegner federn beim Laufen leicht, Breite und Höhe ändern sich periodisch gegeneinander, dezent
- [ ] Lebensbalken über Gegnern: erscheint erst nach dem ersten Schaden, schlichter Balken ohne Zahlen, Höhe und Abstand zum Gegner wie die Randstärke. Gelb, unter 30 % rot als Anzeige für eine spätere Execute-Mechanik. Entfällt, falls es den Bildschirm zu unruhig macht

## Vorerst ausgeklammert

- Mehrere spielbare Charaktere mit eigenen Eigenschaften (vorerst ein Charakter, der aus Einzelteilen aufgebaut wird)
- Crafting über die Basisversion aus Fragmenten hinaus
- Kisten mit Minigame
- Map-Modifikatoren
- Große Bosse als eigene Kämpfe
- Web-Version über pygbag und GitHub Pages
- Mögliche Portierung nach C++ und OpenGL
