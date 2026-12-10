<!--
Regeln für diese README. Der Kommentar bleibt stehen und wird auf GitHub nicht angezeigt.

Wozu die README da ist
- Sie ist die Einstiegsseite für jemanden, der das Repo zum ersten Mal öffnet. Sie beantwortet drei Fragen:
  Was ist das Projekt, warum gibt es es, und wie bringe ich es zum Laufen?
- Sie beschreibt den Zustand, wie er ist, nicht den Weg dorthin. Jeder Satz muss auch in drei Monaten noch
  stimmen, solange sich am Code nichts ändert.

Reihenfolge: vom Allgemeinen zum Speziellen
- Oben steht, was jeder Leser braucht (Titel, ein Satz Kurzbeschreibung, Spielidee).
- Danach folgt, was jemand braucht, der das Spiel starten oder ändern will (Funktionen, Steuerung,
  Voraussetzungen, Einrichten, Rauchtest, Struktur, Wo steht was).
- Unten steht, was nur wenige brauchen (Dokumentation, Hintergrund, lokale Befehle, Herkunft).

Was hineingehört
- Spielidee: das Zielbild des Spiels. Sie darf beschreiben, was es noch nicht gibt, und steht deshalb
  getrennt von den Funktionen.
- Was das Spiel kann / Technik: nur, was im Code fertig ist und läuft, im Präsens. Neue Punkte kommen
  erst hinein, wenn die Funktion fertig ist.
- Befehle zum Einrichten, Starten und Testen, als kopierbare Codeblöcke, die so funktionieren, wie sie dastehen.
- Verweise auf weitere Dokumentation, mit relativen Links (docs/…), damit sie auch im geklonten Repo funktionieren.

Was nicht hineingehört (und wo es stattdessen steht)
- Was gerade getan wird oder als Nächstes kommt: docs/ROADMAP.md.
- Was wann geändert wurde, Meilensteine, Verlauf: Commits und Tagesberichte. Die README ist kein Änderungsprotokoll.
- Ideen, Backlog und Entscheidungen mit Begründung: Gesamtdokumentation außerhalb des Repos.
- Regeln für den Code: docs/architecture.md.
- Einzelwerte, die der Code zeigt (Zahlen, Parameter, Dateiinhalte): Die README nennt, wo etwas steht, nicht den Wert.
- Zwischenstände („vorbereitet“, „geplant“, „in Arbeit“) und Werbesprache.
- Dasselbe an zwei Stellen: Wenn es woanders steht, wird es verlinkt.

Prüfen bei jeder Änderung
- Wörter wie „zurzeit“, „gerade“, „demnächst“, „noch nicht“, „neu“ oder „inzwischen“ verraten einen Zwischenstand.
  Solche Sätze werden umgeschrieben oder gestrichen.
- Die README ist so kurz wie möglich. Wird ein Abschnitt lang oder braucht ihn kaum jemand, kommt er nach docs/
  und wird hier verlinkt.
- Wird eine Funktion entfernt oder geändert, wird die README im selben Zug angepasst.

Quellen
- GitHub Docs, „About the repository README file“:
  https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
- Google Documentation Guide, „READMEs“: https://google.github.io/styleguide/docguide/READMEs
- Standard Readme (Spezifikation von Richard Littauer): https://github.com/RichardLitt/standard-readme
- Art of README (Kira Oakley): https://github.com/hackergrrl/art-of-readme
- Keep a Changelog (Abgrenzung von Änderungsprotokoll und Commits): https://keepachangelog.com/en/1.1.0/
-->

# Bit Survivors

**Ein Roguelike mit Extraction, und dein Build ist eine Platine, die du selbst verkabelst.**

Gekämpft wird wie in einem Survivors-like: Die Waffen feuern automatisch, du steuerst die Bewegung und aktive Fähigkeiten wie Ausweichen oder Parieren. Stärker wirst du aber nicht durch zufällige Level-ups während eines Runs, sondern durch Ausrüstung, die du zwischen den Runs sammelst und gezielt kombinierst, ähnlich wie in Path of Exile. Jeder Run prüft, ob dein Build gut genug ist, und jeder Fund muss erst einmal lebend nach Hause gebracht werden.

Trainingsprojekt in Python und Pygame.

## Spielidee

### Der Build: Module, Kabel und Trigger

Dein Charakter ist eine Platine mit Steckplätzen. In die Steckplätze kommen Module: Waffen und Effekte. Für sich allein tut jedes Modul genau eine Sache. Interessant wird es, wenn du sie miteinander verkabelst.

Ein Kabel ist ein Trigger: Wenn ein bestimmtes Ereignis eintritt, löst es eine Wirkung aus. Ein Beispiel ist „Gegner durch Feuerball getötet → 5 Feuerbälle ab seiner Position“. Ein anderes wäre „Treffer eingesteckt → Schockwelle um den Spieler“. So baust du dir aus einzelnen Fähigkeiten eigene Kombinationen zusammen, die sich gegenseitig auslösen. Kettenreaktionen sind ausdrücklich erwünscht, auch endlose.

Der Build entsteht nicht zufällig, sondern wird zwischen den Runs geplant. Innerhalb eines Runs gibt es keine Stärkeboni. Die Kraft kommt aus dem, was du mitbringst.

### Der Run: Räume, Abzweigungen und Schlüsselkarten

Ein Run führt durch ein Level aus kurzen Räumen mit Abzweigungen, ähnlich einem Dungeon. Es gibt Kampfräume, Rastplätze zum Heilen und Reparieren, Händler und Tresore. Was ein Raum ist, siehst du erst, wenn du ihn entdeckst. Am Ende wartet der Boss. Besuchte Räume bleiben offen, du kannst also zurück, etwa zu einem Tresor, den du vorher gefunden hast.

Der Weg zum Boss ist immer frei. Optionale Räume mit zusätzlicher Beute, Händlern oder einem Nebenausgang sind markiert und brauchen eine Schlüsselkarte, die du unterwegs findest. Jeder Abstecher ist eine Wette, denn deine Lebenspunkte füllen sich nicht von selbst auf: Jeder zusätzliche Kampf kann dich Lebenspunkte und Module kosten, die dir später beim Boss fehlen.

Eine Map ist geschafft, wenn die Fortschrittsleiste voll ist, zum Beispiel nach einer festen Zahl an Kills. Aufleveln im Run gibt es nicht. Über alle Runs hinweg wächst dein Level, im Spiel deine Zugriffsebene: Sie schaltet Gebiete und Module frei, stärker macht dich aber nur die Ausrüstung.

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


## Was das Spiel kann

- Spielfeld größer als das Fenster: Die Kamera folgt dem Spieler und bleibt am Rand stehen, kleinere Maps stehen mittig
- Hintergrundraster aus Hex-Zeichen, Werte pro Map
- Maps mit zufällig spawnenden Gegnern oder mit Gegnern an festen Stellen, auch mit eigenen Werten pro Platzierung (z. B. unsterbliche Übungsziele)
- Kollision jeder Form gegen jede Form: Kreis, Rechteck, Dreieck, Fünfeck, Sechseck
- Trefferregel über Tags (Fraktion, Ebene, Immunität), zentrale Trefferprüfung
- Zwei Gegner: Bits verfolgen den Spieler und senden nach sichtbarem Aufladen eine Welle aus; Bytes halten Abstand, zielen mit einer Linie, die von Gelb nach Rot wechselt, schießen lenkende Kugeln und zerfallen beim Tod in Bits
- Die Rifle des Spielers feuert automatisch auf die nächsten Gegner in Reichweite
- Schüsse kündigen sich an: Während des Aufladens bildet sich die Kugel an der Mündung, beim Abfeuern entsteht eine weiche Druckwelle
- Farbkonzept: Angriffe der Gegner warm (Rot-Orange nach Gold), Angriffe des Spielers kühl (Türkis); Kugeln mit Verlauf, Glanzpunkt, weichem Schatten und dezentem Schweif
- Rückmeldung bei Treffern: Gegner blinken kurz, Splitter fliegen zurück oder bei einem Kill nach vorn durch, tote Gegner zerbröseln
- Lebenspunkte des Spielers mit Anzeige im Sechseck; jeder Treffer zählt; der Spieler dreht sich weich in seine Bewegungsrichtung

## Technik

- Datengetrieben: Gegner, Waffen, Spieler, Maps, Projektilstile und Animationen sind Einträge in `game/data/`. Jede Datei hat Standardwerte, Einträge nennen nur, was abweicht; Tippfehler in Schlüsseln brechen beim Start mit klarer Meldung ab
- Fester Zeitschritt: Die Spiellogik rechnet in gleich großen Schritten, unabhängig von der Bildrate; gezeichnet wird zwischen den Schritten interpoliert
- Zufall für Spiellogik und Optik getrennt; mit festem Startwert (`LOGIC_SEED` in `game/config.py`) läuft ein Spiel bei gleichen Eingaben exakt gleich ab

## Steuerung

| Taste | Aktion |
|---|---|
| W A S D | Bewegen, auch diagonal |
| E | Waffensysteme ein- und ausschalten |
| Q | nur im Debug-Modus (`DEBUG` in `game/config.py`): Spieler heilen |

Gefeuert wird automatisch, solange die Waffensysteme eingeschaltet sind.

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

Das Spiel immer vom Projektordner aus starten. Die Imports (`from game.systems.shapes import ...`) gehen vom Projektordner aus.

## Rauchtest

```bash
uv run python tests/smoke_test.py
```

Startet das Spiel ohne Fenster und lässt es eine Minute Spielzeit laufen. Bricht es mit einer Fehlermeldung ab, schlägt der Test fehl (Exit-Code 1), sonst ist er bestanden. Er findet, was beim Laufen abstürzt (falsche Namen, fehlende Imports, fehlende Schlüssel in Einträgen), nicht, ob etwas falsch aussieht oder sich falsch verhält. Nach jedem Umbau einmal laufen lassen.

## Projektstruktur

```
main.py                 Einstiegspunkt
game/
  config.py             allgemeine Grundwerte
  game_loop.py          Spielschleife, Sprite-Groups
  data/                 Definitionen: Gegner, Waffen, Spieler, Maps, Projektilstile, Animationen
  objects/              Spieler, Gegner, Waffen, Projektile, Effekte, Spielfeld
  systems/              Formen, Kollision, Treffer, KI, Kamera, Hintergrundraster, Spawner, Standardwerte, Grafik
assets/                 Schriften, Grafiken und Sounds
docs/                   Architektur, Roadmap
tests/                  Rauchtest
```

## Wo steht was

Was du einstellen willst und in welcher Datei. Alle Inhalte sind Einträge in `game/data/`, Code muss dafür nicht geändert werden.

| Ich will … | Datei | Wo darin |
|---|---|---|
| Reichweite, Schaden, Feuerrate, Anzahl, Tempo, Lenkung einer Waffe ändern | `game/data/weapon_data.py` | Eintrag der Waffe, Block „Gameplay“ |
| Wie lange und wie schnell ein Projektil fliegt | `game/data/weapon_data.py` | ebenfalls „Gameplay“: Projektilwerte gehören zur Waffe, die es abfeuert |
| Form und Größe eines Projektils | `game/data/weapon_data.py` | Block „Look“ |
| Farbe, Verlauf, Glanz der Projektile | `game/data/projectile_style_data.py` | ein Stil pro Seite, die Waffe nennt ihn in `projectile_style` |
| Eine neue Waffe | `game/data/weapon_data.py` | neuer Eintrag `<seite>_<waffe>`, nur Pflichtwerte und was vom Standard abweicht |
| Was für alle Waffen gilt, die nichts anderes sagen | `game/data/weapon_data.py` | `WEAPON_DEFAULTS` |
| Gegner: Leben, Tempo, Farben, Waffen, was beim Tod passiert | `game/data/enemy_data.py` | Eintrag des Gegners, Block „Gameplay“ |
| Was für alle Gegner gilt, die nichts anderes sagen | `game/data/enemy_data.py` | `ENEMY_DEFAULTS` |
| Alle Einstellungen, die es für Waffen, Gegner, Spieler, Maps, Animationen oder Stile gibt | die jeweilige `*_data.py` | `*_DEFAULTS` oben in der Datei: vollständige Liste, `REQUIRED` muss jeder Eintrag setzen |
| Spieler: Leben, Tempo, Waffen, Aussehen | `game/data/player_data.py` | `PLAYER_DEFINITION` |
| Spielfeldgröße, Hintergrund, welche Gegner wie oft spawnen | `game/data/map_data.py` | Eintrag der Map |
| Gegner an festen Stellen, mit eigenen Werten nur für diese Stelle | `game/data/map_data.py` | `place_enemies` im Eintrag der Map |
| Mit welcher Map das Spiel startet (z. B. Testraum) | `game/config.py` | `START_MAP` |
| Partikel, Druckwelle, Schweif, Einflug-Stücke | `game/data/animation_data.py` | Voreinstellung, die Waffe oder Gegner beim Namen nennen |
| Fenstergröße, Debug, Trefferblitz, Kantenglättung | `game/config.py` | |

Namen von Waffen und Projektilstilen beginnen mit der Seite: `player_…` oder `enemy_…`.

## Dokumentation

- [Architektur](docs/architecture.md): Regeln und Gestaltungsprinzipien für den Code
- [Roadmap](docs/ROADMAP.md): der aktuelle Plan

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

*Das Grundgerüst basiert auf dem Asteroids-Projekt von Boot.dev und wurde von mir zu einem eigenen Spiel weiterentwickelt.*
