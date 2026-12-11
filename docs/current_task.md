# Aktuelle Aufgabe

## Aufgabe 14: Tastenbelegung über Aktionen (Command-Muster)
**Ziel-Dateien:** `game/systems/input.py`, neu `game/systems/actions.py`, geändert `game/game_loop.py` und `game/objects/player.py`; Doku `README.md`, `docs/architecture.md`, `docs/ROADMAP.md`

### 1. Ziel
Keine Datei außer `game/systems/input.py` liest Tasten, und nur `game/data/input_data.py` nennt sie. Das Spiel verhält sich danach wie vorher, mit der neuen Belegung: T schaltet die Waffen, F heilt im Debug-Modus, W A S D bewegen.

### 2. Gegebenes Material
**Erledigt (Schritt 1 und 2):** `game/data/input_data.py`

```python
KEY_BINDINGS = {
    "weapon_toggle": pygame.K_t,
    "repair_cycle": pygame.K_f,
    "move_up": pygame.K_w,
    "move_down": pygame.K_s,
    "move_left": pygame.K_a,
    "move_right": pygame.K_d,
}
```

**Begonnen (Schritt 3):** `game/systems/input.py` enthält die Imports, eine Liste `events` mit zwei Beispiel-Events (nur zum Verstehen, wird am Ende von Schritt 3 gelöscht) und den Anfang von `get_actions(events)`.

**Was ankommt:** `pygame.event.get()` liefert pro Frame eine Liste von Events. Ein Event ist eine Nachricht von pygame, dass etwas passiert ist. Jedes Event hat `type`; Tasten-Events haben zusätzlich `key`.

| Event | `event.type` | `event.key` |
|---|---|---|
| T gedrückt | `pygame.KEYDOWN` | `pygame.K_t` (116) |
| Maus bewegt | `pygame.MOUSEMOTION` | gibt es nicht, Zugriff wirft einen Fehler |

**Stellen, die heute Tasten lesen:**
- `game/game_loop.py`, in der Schleife über `pygame.event.get()`: E ruft `player.switch_weapons()`, Q ruft im Debug-Modus `heal(player, 10)`.
- `game/objects/player.py`: `update()` holt `pygame.key.get_pressed()`, `get_facing(keys)` bildet daraus mit `K_d`, `K_a`, `K_s`, `K_w` die Richtung.

**Vorbild für Name → Funktion:** `EFFECTS` in `game/systems/effects.py`.

### 3. Benötigte Werkzeuge
- Schleife über eine Liste, Schleife über `dict.items()` (Schlüssel und Wert zugleich)
- Zugriff auf gespeicherte Werte eines Objekts mit dem Punkt (`event.type`, `event.key`)
- Dictionary mit Funktion als Wert: ohne `()` aufbewahrt, mit `()` aufgerufen

### 4. Was du tust
Pro Schritt ein Ergebnis, das geprüft wird, bevor der nächste beginnt.

3. **Tastendruck übersetzen:** `get_actions(events)` in `game/systems/input.py` fertigstellen. Danach die Beispiel-Liste `events` aus `input.py` löschen.
4. **Aktionen ausführen:** `game/systems/actions.py` mit einer Funktion pro Aktion und dem Dictionary `ACTIONS` (Aktionsname → Funktion). `game_loop.py` holt die Aktionen mit `get_actions()` und ruft für jede die Funktion auf; die Abfragen auf E und Q verschwinden. Die Bedingung „nur im Debug-Modus“ steht in der Funktion `repair_cycle`, nicht in `game_loop.py`.
5. **Gehaltene Tasten:** `get_direction()` in `game/systems/input.py` liest `pygame.key.get_pressed()` und bildet die Richtung über `KEY_BINDINGS`. `Player.update()` benutzt sie; `get_facing()` und der Aufruf von `get_pressed()` verschwinden aus `player.py`.
6. **Prüfen und aufräumen:** Spiel starten, Rauchtest `uv run python tests/smoke_test.py`, README (Tabelle „Steuerung“: T und F statt E und Q, Bewegung), `docs/architecture.md` (Regel: nur `input.py` liest Tasten, nur `input_data.py` nennt sie), Roadmap-Punkte abhaken.

### 5. Fertig, wenn
- `grep -rn "pygame.K_" game --include="*.py"` findet nur `game/data/input_data.py`.
- `grep -rn "get_pressed\|KEYDOWN" game --include="*.py"` findet nur `game/systems/input.py`.
- T schaltet die Waffen, F heilt im Debug-Modus um 10 und ohne Debug-Modus nicht, W A S D bewegen wie vorher, auch schräg.
- Der Rauchtest besteht.

### Referenzlösung & Soll-Zustand

**Schritt 3, `game/systems/input.py`:**

```python
import pygame
from game.data.input_data import KEY_BINDINGS


def get_actions(events):
    actions = []
    for event in events:
        if event.type == pygame.KEYDOWN:
            for action, key in KEY_BINDINGS.items():
                if event.key == key:
                    actions.append(action)
    return actions
```

Testfälle:
- `get_actions([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_t)])` → `["weapon_toggle"]`
- `get_actions([pygame.event.Event(pygame.MOUSEMOTION, pos=(400, 300))])` → `[]`
- `get_actions([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)])` → `["move_up"]` (hat in `ACTIONS` keine Funktion und wird in Schritt 4 übergangen)

**Schritt 4, `game/systems/actions.py`:**

```python
from game import config as c
from game.systems.combat import heal


def weapon_toggle(player):
    player.switch_weapons()


def repair_cycle(player):
    if c.DEBUG:
        heal(player, 10)


ACTIONS = {
    "weapon_toggle": weapon_toggle,
    "repair_cycle": repair_cycle,
}
```

`game/game_loop.py`, Schleife über die Events: `pygame.event.get()` einmal in eine Variable `events`; `QUIT` wie bisher; danach

```python
for action in get_actions(events):
    if action in ACTIONS:
        ACTIONS[action](player)
```

**Schritt 5, `game/systems/input.py`:**

```python
def get_direction():
    keys = pygame.key.get_pressed()
    return pygame.Vector2(
        keys[KEY_BINDINGS["move_right"]] - keys[KEY_BINDINGS["move_left"]],
        keys[KEY_BINDINGS["move_down"]] - keys[KEY_BINDINGS["move_up"]],
    )
```

`Player.update()`: `facing = get_direction()` statt `keys = pygame.key.get_pressed()` und `facing = self.get_facing(keys)`; `get_facing()` wird gelöscht.
