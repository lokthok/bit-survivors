# Bit Survivors

**Ein Survivors-Like mit Extraction, und dein Build ist eine Platine, die du selbst verkabelst.**

Gekämpft wird wie in Vampire Survivors: Die Waffen feuern automatisch, du steuerst nur die Bewegung. Stärker wirst du aber nicht durch zufällige Level-ups während eines Runs, sondern durch Ausrüstung, die du zwischen den Runs sammelst und gezielt kombinierst, ähnlich wie in Path of Exile. Jeder Run prüft, ob dein Build gut genug ist, und jeder Fund muss erst einmal lebend nach Hause gebracht werden.

Trainingsprojekt in Python und Pygame.

## Spielidee

### Der Build: Module, Kabel und Trigger

Dein Charakter ist eine Platine mit Steckplätzen. In die Steckplätze kommen Module: Waffen und Effekte. Für sich allein tut jedes Modul genau eine Sache. Interessant wird es, wenn du sie miteinander verkabelst.

Ein Kabel ist ein Trigger: Wenn ein bestimmtes Ereignis eintritt, löst es eine Wirkung aus. Ein Beispiel ist „Gegner durch Feuerball getötet → 5 Feuerbälle ab seiner Position“. Ein anderes wäre „Treffer eingesteckt → Schockwelle um den Spieler“. So baust du dir aus einzelnen Fähigkeiten eigene Kombinationen zusammen, die sich gegenseitig auslösen. Kettenreaktionen sind ausdrücklich erwünscht, auch endlose.

Der Build entsteht nicht zufällig, sondern wird zwischen den Runs geplant. Innerhalb eines Runs gibt es keine Stärkeboni. Die Kraft kommt aus dem, was du mitbringst.

### Der Run: Räume, Abzweigungen und Schlüsselkarten

Ein Run führt durch ein Level aus kurzen Räumen mit Abzweigungen, ähnlich einem Dungeon. Es gibt Kampfräume, Rastplätze zum Heilen und Reparieren, Händler und Tresore. Was ein Raum ist, siehst du erst, wenn du ihn entdeckst. Am Ende wartet der Boss. Besuchte Räume bleiben offen, du kannst also zurück, etwa zu einem Tresor, den du vorher gefunden hast.

Der Weg zum Boss ist immer frei. Optionale Räume mit zusätzlicher Beute, Händlern oder einem Nebenausgang sind markiert und brauchen eine Schlüsselkarte, die du unterwegs findest. Jeder Abstecher ist eine Wette, denn deine Lebenspunkte füllen sich nicht von selbst auf: Jeder zusätzliche Kampf kann dich Lebenspunkte und Module kosten, die dir später beim Boss fehlen.

Eine Map ist geschafft, wenn die Fortschrittsleiste voll ist, zum Beispiel nach einer festen Zahl an Kills. Erfahrungspunkte gibt es nicht.

### Extraction: Beute muss nach Hause

Was du ausgerüstet hast, ist sicher und bleibt auch beim Tod erhalten. Was du unterwegs findest, landet im Inventar und kann im laufenden Run nicht angelegt werden. Stirbst du, ist das Inventar weg.

So endet ein Run, vom besten zum schlechtesten Fall:

1. **Boss besiegen oder einen seltenen Nebenausgang finden:** Das ganze Inventar kommt mit, beim Boss zusätzlich seine Beute.
2. **Tresor:** Mit einer Marke, die zufällig droppt, und viel Währung schickst du genau einen Gegenstand vorab nach Hause.
3. **Tod:** Alles im Inventar ist verloren. Nur ein sicherer Slot liefert Fragmente, aus denen sich die Grundversion eines Gegenstands herstellen lässt.

Findest du einen besonders guten Gegenstand, musst du entscheiden: gezielt einen Tresor ansteuern, wenn du eine Marke hast, oder alles auf den Weg zum Boss setzen.

### Treffer vermeiden

Jeder echte Treffer soll wehtun. Lebenspunkte stehen für die Unversehrtheit der Hardware. Sie regenerieren nicht von allein und bleiben über alle Maps eines Runs bestehen, aufgefüllt werden sie nur an Rastplätzen.

Dazu kommt Modulschaden: Bei jedem Treffer besteht die Chance, dass eines deiner Module beschädigt wird. Es arbeitet dann für den Rest des Runs schwächer, eine Waffe feuert zum Beispiel nur noch halb so schnell. Ein Schild fängt genau einen Treffer ab und lädt sich wieder auf, wenn du eine Weile nicht getroffen wirst.

Damit das fair bleibt, greifen Gegner nicht über bloße Berührung an, sondern mit angekündigten Angriffen, die man lesen und denen man ausweichen kann. Das **Bit** läuft auf dich zu, lädt sich sichtbar auf und sendet eine Welle um sich aus. Das **Byte** schießt aus der Distanz und zerfällt beim Tod in Bits. Gegner haben Rollen und wirken in Gruppen: Einige blockieren und lenken ab, andere kontern bestimmte Spielweisen, etwa reine Nahkampf-Builds.

Das vollständige Konzept steht in [docs/concept.md](docs/concept.md).

## Aktueller Stand

Meilenstein 1 (Grundgerüst) ist abgeschlossen, an Meilenstein 2 (Kampf und Lebenspunkte) wird gearbeitet.

- Spielfeld größer als das Fenster, die Kamera folgt dem Spieler und bleibt am Rand stehen
- Hintergrundraster aus Hex-Zeichen, das sich mit der Welt bewegt
- Bits spawnen außerhalb des Bildschirms, laufen auf den Spieler zu und schieben sich gegenseitig weg
- Die Standardwaffe ist eine eigene Klasse `Weapon` und feuert automatisch auf das nächste Bit in Reichweite, die Projektile verfolgen ihr Ziel

Als Nächstes kommen Zielauswahl für mehrere Projektile, eine Basisklasse für Gegner mit Lebenspunkten und der Angriff des Bits. Alle Meilensteine: [docs/ROADMAP.md](docs/ROADMAP.md).

## Steuerung

| Taste | Aktion |
|---|---|
| W A S D | Bewegen, auch diagonal |

Gefeuert wird automatisch.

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

Das Spiel immer vom Projektordner aus starten. Die Imports (`from game.core.circleshape import ...`) gehen vom Projektordner aus.

## Projektstruktur

```
main.py                 Einstiegspunkt
game/
  settings.py           Grundwerte, nach Klassen gruppiert
  game_loop.py          Spielschleife, Sprite-Groups
  core/                 Basisklassen ohne Spielinhalt, Kamera
  entities/             Spieler und Gegner
    enemies/
  maps/                 Spielfeld und Hintergrundraster
  weapons/              Waffen (Weapon) und Projektile (Bullet)
  systems/              Logik über viele Objekte, z. B. Spawner, Separation
assets/                 Schriften, Grafiken und Sounds
docs/                   Konzept, Architektur, Roadmap, Entscheidungen
```

## Dokumentation

- [Spielkonzept](docs/concept.md): Spielablauf, Run und Level, Extraction, Kampfdesign, Verkabelung
- [Architektur](docs/architecture.md): Projektstruktur, Spielschleife, Sprite-Groups, Koordinatensysteme
- [Waffen](docs/weapons.md) und [Gegner](docs/enemies.md)
- [Entscheidungen](docs/decisions.md): getroffene Grundsatzentscheidungen mit Begründung
- [Roadmap](docs/ROADMAP.md): Meilensteine nach Abhängigkeiten

## Hintergrund

Ursprünglich war Bit Survivors in C++ mit OpenGL geplant. Das war für den Einstieg zu viel auf einmal: Build-System, Speicherverwaltung und Grafik-API gleichzeitig, bevor überhaupt etwas Spielbares entsteht. Deshalb wechselte das Projekt auf Python und Pygame, hier steht die Spiellogik im Vordergrund. Ob das Spiel später nach C++ und OpenGL portiert wird, entscheide ich, wenn die Python-Version fertig ist.

## Lokaler Befehl `runbs`

`runbs` startet das Spiel von überall aus. Der Befehl gilt nur auf dem eigenen Rechner und steht deshalb nicht in `dotfiles`, sondern in `~/.zshrc.local`.

Einen eventuell vorhandenen alten `runbs`-Alias entfernen, den neuen anhängen und laden:

```bash
sed -i '' '/alias runbs=/d' ~/.zshrc.local
echo "alias runbs='(cd ~/codeforge/github/lokthok/bit-survivors && uv run main.py)'" >> ~/.zshrc.local
source ~/.zshrc.local
```

Die Klammern starten das Spiel in einer Subshell. Das aktuelle Terminal bleibt dadurch im bisherigen Ordner.

*Das Grundgerüst basiert auf dem Asteroids-Projekt von Boot.dev und wurde von mir zu einem Survivors-Like erweitert.*
