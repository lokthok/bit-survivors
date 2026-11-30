# Entscheidungen

Grundsatzentscheidungen mit Begründung. Neue Einträge kommen unten dazu.

## Python und Pygame statt C++ und OpenGL

Ursprünglich war das Spiel in C++ mit OpenGL geplant. Build-System, Speicherverwaltung und Grafik-API gleichzeitig zu lernen, bevor etwas Spielbares entsteht, war zu viel auf einmal. Mit Python und Pygame steht die Spiellogik im Vordergrund. Eine spätere Portierung nach C++ und OpenGL bleibt offen und wird entschieden, wenn die Python-Version fertig ist.

## Asteroids von Boot.dev als Ausgangspunkt

Das Asteroids-Projekt liefert bereits Spielschleife, Sprite-Groups, Kreis-Kollision und Projektile. Bit Survivors baut darauf auf, statt bei null anzufangen.

## uv für Python-Version und Abhängigkeiten

uv verwaltet Python-Version (`.python-version`), virtuelle Umgebung und Abhängigkeiten. `uv.lock` wird committet, damit auf jedem Rechner exakt dieselben Versionen installiert werden.

## Ordner nach Rolle im Spiel

Code liegt im Paket `game/`, sortiert nach Rolle: `core/`, `entities/`, `weapons/`, `systems/`. Neue Unterordner entstehen erst bei Bedarf.

## Spiellogik in 2D-Weltkoordinaten, Darstellung getrennt

Alle Spiellogik rechnet auf einer flachen Ebene in Weltkoordinaten. Nur das Zeichnen rechnet in Bildschirmkoordinaten und entscheidet über die Optik. Ob das Spiel reines 2D bleibt oder pseudo-isometrisch mit geometrischen Formen dargestellt wird, ist damit eine reine Darstellungsfrage und kann später entschieden werden.

## Build aus Gegenständen, Stats aus Meta-Progression

Wie bei Vampire Survivors entsteht der Build während eines Runs aus gefundenen Gegenständen mit Stufen und Fusionen. Dauerhafte Stat-Verbesserungen gibt es über die Meta-Progression zwischen den Runs.

## Dokumentation im Repo statt GitHub-Wiki

Dokumentation liegt in `docs/` und wird zusammen mit dem Code versioniert. Ein GitHub-Wiki wäre ein separates Repository; Code- und Doku-Änderungen ließen sich nicht im selben Commit festhalten.
