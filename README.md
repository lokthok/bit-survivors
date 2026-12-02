# Bit Survivors

Ein Survivors-Like mit Action-RPG-Progression in Python mit Pygame. Trainingsprojekt.

## Hintergrund

Ursprünglich war Bit Survivors in C++ mit OpenGL geplant. Das war für den Einstieg zu viel auf einmal: Build-System, Speicherverwaltung und Grafik-API gleichzeitig, bevor überhaupt etwas Spielbares entsteht. Deshalb wechselt das Projekt auf Python und Pygame. Hier steht die Spiellogik im Vordergrund.

Ausgangspunkt ist das Asteroids-Projekt von Boot.dev. Darauf baut Bit Survivors schrittweise auf: Gegner, die den Spieler verfolgen, automatische Waffen, dazu Ausrüstung, die zwischen den Runs dauerhaft aufgebaut wird, und Runs über eine Knotenkarte mit Extraction. Das Spielkonzept steht in [docs/concept.md](docs/concept.md).

Ob das Spiel später nach C++ und OpenGL portiert wird, entscheide ich, wenn die Python-Version fertig ist.

## Roadmap

Geplante Features und aktueller Stand: siehe [docs/ROADMAP.md](docs/ROADMAP.md).

Aufbau des Codes und getroffene Entscheidungen: siehe [docs/](docs/README.md).

## Voraussetzungen

- [uv](https://docs.astral.sh/uv/)
- Python 3.13 (installiert uv bei Bedarf automatisch, siehe `.python-version`)

## Einrichten und starten

```bash
git clone https://github.com/lokthok/bit-survivors.git
cd bit-survivors
uv sync
uv run main.py
```

`uv sync` legt die virtuelle Umgebung `.venv/` an und installiert die Abhängigkeiten in genau den Versionen aus `uv.lock`.

## Projektstruktur

```
main.py                 Einstiegspunkt
game/
  settings.py           Konstanten (Fenstergröße, Geschwindigkeiten, ...)
  game_loop.py          Spielschleife, Sprite-Groups
  core/                 Basisklassen ohne Spielinhalt, Kamera
  entities/             Spieler und Gegner
    enemies/
  maps/                 Spielfeld und Hintergrundraster
  weapons/              Waffen und Projektile
  systems/              Logik über viele Objekte, z. B. Spawner
assets/                 Schriften, Grafiken und Sounds
```

Das Spiel immer vom Projektordner aus starten. Die Imports (`from game.core.circleshape import ...`) gehen vom Projektordner aus.

## Lokaler Befehl `runbs`

`runbs` startet das Spiel von überall aus. Der Befehl gilt nur auf dem eigenen Rechner und steht deshalb nicht in `dotfiles`, sondern in `~/.zshrc.local`.

Einen eventuell vorhandenen alten `runbs`-Alias entfernen, den neuen anhängen und laden:

```bash
sed -i '' '/alias runbs=/d' ~/.zshrc.local
echo "alias runbs='(cd ~/codeforge/github/lokthok/bit-survivors && uv run main.py)'" >> ~/.zshrc.local
source ~/.zshrc.local
```

Die Klammern starten das Spiel in einer Subshell. Das aktuelle Terminal bleibt dadurch im bisherigen Ordner.

*Das Grundgerüst basiert auf dem Asteroids-Projekt von Boot.dev und wurde von mir zu einem Vampire-Survivors-artigen Spiel erweitert.*
