# Spielkonzept

## Grundidee

Ein Extraction-Spiel in Runs mit der Progression eines Action-RPGs nach dem Vorbild von Path of Exile. Der Spieler dringt in Runs in Bereiche des alten Netzes ein, in denen er noch nicht war, um bessere Ausrüstung zu erbeuten. Ein Run führt durch mehrere Räume bis zum Ziel; wer unterwegs etwas Gutes findet, kann den Run vorzeitig verlassen. Der Charakter wird über Ausrüstung dauerhaft aufgebaut, ein Run prüft, ob der Build gut genug ist.

Begonnen hat das Projekt als Survivors-like, davon bleibt der Kampf: automatische Angriffe, der Spieler steuert die Bewegung. Massen an Gegnern sind aber nicht mehr der Normalfall, sondern eine Raumvariante unter vielen. Der Reiz liegt in der Abwechslung der Räume: Statt einer einzigen Spielschleife (wie die reinen Kämpfe in Slay the Spire) kann jeder Raum eine eigene Aufgabe stellen, und Optik und Ablauf lassen sich pro Raumtyp frei gestalten.

Abgrenzung zu Vampire Survivors: Der Build entsteht nicht zufällig während eines Runs, und Rerolls oder Bannen sind nicht nötig, um ihn zu erzwingen. Er wird zwischen den Runs gezielt zusammengestellt und durch Beute verbessert.

Die technische Umsetzung steht in [architecture.md](architecture.md), die Reihenfolge des Ausbaus in der [Roadmap](ROADMAP.md).

## Thema

- Der Spieler ist ein Hacker, der mit einem virtuellen Abbild in alte Netze eindringt, in das, was vom früheren Internet übrig ist (Vorbilder: Shadowrun, die Blackwall aus Cyberpunk). Das passt zur Optik: ein glatter, moderner Spieler in einer bewusst pixeligen Welt.
- Ein Run ist ein Einbruch in ein Zielsystem. Jeder Raum des Levels ist ein Subsystem davor, durch das man sich hackt. Der Hauptausgang ist das Zielsystem selbst, dort liegen das Missionsziel und die wichtigste Beute.
- Die Abwehr eines Systems heißt ICE (Intrusion Countermeasures Electronics, Begriff aus William Gibsons *Neuromancer*, von Shadowrun übernommen). Bits, Bytes und alle weiteren Gegner sind ICE, das Zielsystem wird von schwarzem ICE geschützt.
- Beute ist nichts Physisches, sondern Softwarefragmente und alte Hacks: Code, den keiner mehr ganz versteht, der aber funktioniert. Das begründet mehrere Mechaniken:
  - **Seltenheit:** Je älter und unverstandener ein Fragment ist, desto stärker ist es.
  - **Zusatzeffekte:** Nebenwirkungen von Code, den niemand mehr durchschaut.
  - **Fragmente im sicheren Slot:** Aus Bruchstücken eines Hacks lässt sich seine Basisversion wiederherstellen.
  - **Endlosschleifen bei der Verkabelung:** erlaubt, weil man die Hacks nicht ganz unter Kontrolle hat.

### Zielsystem statt klassischem Boss

- Der Boss am Hauptausgang ist kein besonderer Gegner, sondern ein Raum mit eigener Siegbedingung. Möglich sind ein klassischer Gegner mit Lebensbalken, eine Bullet Hell, die man überleben muss, eine reine Ausweich- oder Geschicklichkeitspassage oder ein wechselndes Rätsel unter Zeitdruck mit zusätzlichen Gimmicks.
- Der letzte Kampf soll Abwechslung bringen und nicht immer nur darin bestehen, mit den Waffen draufzuhalten.
- Technische Voraussetzung: Die Siegbedingung eines Raums ist austauschbar statt fest „X Kills“. Ein neuer Bosstyp kostet dann nur seine eigene Mechanik und nicht jedes Mal ein eigenes kleines Projekt. Baut auf den Raumtypen aus Meilenstein 16 auf (Überlebensraum, Fallenraum).

## Spielablauf

### Run und Level

- Ein Run führt durch ein Level aus mehreren kurzen Räumen, die mit Abzweigungen verbunden sind. Technisch ist das Level ein Graph aus Räumen.
- Wie das Level dargestellt wird, ist noch offen: als Knotenkarte, auf der man den nächsten Raum wählt (Vorbild: Slay the Spire), oder als Räume mit Türen und Minimap (Vorbild: The Binding of Isaac). Entschieden wird in Meilenstein 10.
- Am Ende des Levels steht der Boss. Er ist der Hauptausgang und zugleich die wichtigste Quelle für Beute.
- Nebel des Krieges: Welcher Raum welchen Typ hat, ist erst sichtbar, wenn er entdeckt ist.
- Besuchte Räume bleiben begehbar, z. B. um zu einem früher entdeckten Tresor zurückzukehren. Damit der Rückweg durch leere Räume keine tote Zeit wird, wählt man das Ziel auf der Karte bzw. Minimap und wird direkt hinteleportiert, oder der Charakter fährt automatisch und stark beschleunigt dorthin.
- Raumtypen (Ausbaustufen):
  - **Kampf:** Map mit einer Zusammenstellung von Gegnern.
  - **Rast:** Lebenspunkte auffüllen oder ein beschädigtes Modul reparieren.
  - **Tresor:** ein Gegenstand kann nach Hause geschickt werden.
  - **Händler:** verkauft gegen Währung aus dem Run, z. B. Tresor-Marken und Schlüsselkarten.
  - **Nebenausgang:** sehr selten, Run ohne Verluste verlassen.
  - **Boss:** Hauptausgang.
  - **Überleben:** Wellen über eine feste Zeit, im Stil eines Survivors-like.
  - **Puzzle:** Rätsel statt Kampf.
  - **Schleichen:** Sicherheitssysteme wie Kameras und Geschütze mit Sichtkegeln umgehen, zerstören oder hacken.
  - **Zerfall:** Der Raum zerlegt sich laufend, der Spieler muss flüchten.
  - **Minigame:** eigene kleine Spielregeln.
  - später: Ereignis, Miniboss, erkundbare Map.
- Bonus für eine Map ohne erlittenen Schaden (z. B. mehr Währung).
- Seltene Sonderereignisse wie besondere Schatzkisten oder fliehende Beutegegner (Vorbild: Loot Goblins in Diablo). Sie sind der typische Anlass, einen Fund über Tresor oder sicheren Slot retten zu wollen.

### Maps und Fortschrittsleiste

- Es gibt keine Erfahrungspunkte. Die Leiste zeigt den Fortschritt der aktuellen Map.
- Steht sie auf 100 %, ist die Map geschafft und der Spieler kann sie verlassen.
- Raumtypen (Ausbaustufen):
  - **Kampfraum:** Fortschritt über Kills. Die benötigte Zahl steht vorher fest.
  - **Überlebensraum:** Fortschritt über Zeit.
  - **Fallenraum:** nur ausweichen, z. B. Blitze, keine Gegner. Fortschritt über Zeit, jeder Treffer setzt den Timer zurück (z. B. +10 s).
  - später: **erkundbare Map** mit vorab platzierten Gegnern und einem Ausgang, der erreicht werden muss.

### Optionale Räume und Schlüsselkarten

- Der Hauptweg zum Boss ist immer offen.
- Optionale Räume (zusätzliche Kampfräume mit Beute, Tresor, Händler, Nebenausgang) sind als solche markiert und lassen sich nur mit einer **Schlüsselkarte** öffnen. Schlüsselkarten droppen von Gegnern oder liegen in Räumen und werden beim Öffnen verbraucht.
- Eine eigene Ressource für die Bewegung im Level gibt es nicht. Das Risiko beim Erkunden tragen die Lebenspunkte: Sie regenerieren nicht, und jeder zusätzliche Kampfraum kann Lebenspunkte und Module kosten. Erkunden ist damit eine Wette.

### Währung

- Währung existiert nur innerhalb eines Runs. Außerhalb der Runs wird nicht mit Geld gehandelt.
- Ausgegeben wird sie am Tresor und beim Händler.
- Ein Gegenstand kann einen Startbetrag für den nächsten Run mitgeben. Nur so wird Währung indirekt aus einem Run hinausgetragen.

### Schild, Lebenspunkte und Modulschaden

- **Schild:** fängt genau einen Treffer ab. Er lädt sich wieder auf, wenn der Spieler eine Zeit lang (z. B. 5 s) nicht getroffen wird. Ein Treffer auf den Schild verursacht keinen Schaden an Lebenspunkten oder Modulen. Später können Skills den Schild auf Knopfdruck aufladen oder verstärken.
- **Lebenspunkte** stehen für die Integrität der Hardware. Sie regenerieren nicht passiv und bleiben über alle Maps eines Runs erhalten. Aufgefüllt werden sie nur an Rastplätzen.
- **Modulschaden:** Bei jedem echten Treffer (nicht Schild) besteht die Chance, dass ein ausgerüstetes Modul beschädigt wird. Ein beschädigtes Modul arbeitet für den Rest des Runs schwächer (z. B. halbe Feuerrate, halber Schaden) oder gar nicht.
- Modulschaden gilt nur im laufenden Run und wird am Rastplatz repariert, als Alternative zum Heilen.
- Zu viel Schaden insgesamt führt zum Tod.
- Risiko Abwärtsspirale (beschädigt → schwächer → öfter getroffen): Gegenmittel sind Schild, Reparatur an Rastplätzen und das Balancing der Schadenschance.

### Extraction und Ausgänge

- **Ausgerüstete** Gegenstände sind sicher und bleiben auch beim Tod erhalten.
- Unterwegs gefundene Beute liegt im **Inventar**. Sie kann während des Runs nicht angelegt werden.
- Der Run hat ein festes Ziel: Den Boss besiegen oder einen Nebenausgang erreichen. Ein Run lässt sich nicht beliebig zwischendurch beenden.

Mögliche Enden eines Runs, vom besten zum schlechtesten:

1. **Boss besiegt oder Nebenausgang erreicht:** Das gesamte Inventar kommt ins Lager, beim Boss zusätzlich seine Beute.
2. **Tresor:** Genau ein Gegenstand wurde unterwegs vollständig gesichert.
3. **Tod:** Das Inventar geht verloren. Nur der sichere Slot liefert Fragmente.

### Tresor (Gegenstand nach Hause schicken)

- In einem Tresorraum kann genau ein Gegenstand aus dem Inventar ins Lager geschickt werden, vollständig mit allen Zusatzeffekten.
- Voraussetzung ist eine **Marke**. Sie droppt zufällig von Gegnern oder ist gelegentlich beim Händler zu kaufen.
- Das Verschicken kostet zusätzlich viel Währung, auch im späteren Spielverlauf.
- Tresorräume erscheinen zufällig im Level und sind nicht garantiert.
- Marken verfallen am Ende des Runs und lassen sich nicht ansammeln.
- Ziel: Findet der Spieler eine Marke und einen wertvollen Gegenstand, steuert er bewusst einen Tresorraum an. Dafür muss einer auf dem verbleibenden Weg liegen oder schon entdeckt sein, notfalls läuft er zurück.

### Sicherer Slot (Vorbild: Arc Raiders)

- Ein Inventarplatz, dessen Inhalt beim Tod nicht vollständig verloren geht.
- Der Gegenstand wird dabei zerstört. Gerettet werden nur **Fragmente**, je nach Seltenheit z. B. ein Drittel bis ein Zehntel.
- Aus genug Fragmenten lässt sich ausschließlich die **Basisversion** des Gegenstands herstellen, ohne Zusatzeffekte.
- Zweck: Ein geplanter Build lässt sich in seiner Grundform zuverlässig zusammenbauen und spielen. Für den vollen Ausbau mit Zusatzeffekten braucht es Boss, Nebenausgang oder Tresor.

### Stärke und Progression

- Die Stärke kommt aus der mitgebrachten Ausrüstung. Innerhalb eines Runs gibt es vorerst keine Boni.
- Stärker wird der Spieler zwischen den Runs, indem er neue Beute anlegt. Die Runs sind kurz, damit diese Schleife schnell läuft.
- Die Schwierigkeit hängt von der Wahl des Levels und der Räume ab und nicht von einem Machtzuwachs im Run.
- Option für später: vorübergehende Run-Boni als eigener Raumtyp (Ereignis mit Auswahl), falls sich Runs zu flach anfühlen.

## Fortbewegung

- **Grundbewegung:** WASD mit Diagonalen. Mehr gehört nicht zur Grundsteuerung, auch kein Dash.
- **Antrieb** als Ausrüstung, bestimmt das Fahrverhalten:
  - Beine: normales Laufen.
  - Räder bzw. Rollen.
  - Ketten: Panzersteuerung (W/S vor und zurück, A/D drehen).
  - Schweben: rutscht mit Trägheit wie ein Airhockey-Puck, keine scharfen Kurven, dafür immun gegen Bodeneffekte.
- **Mobilitätsmodul** in einem eigenen festen Slot, auf Tastendruck: Dash, kurzer Teleport, Geschwindigkeitsschub, Ansturm auf einen Gegner, Enterhaken, Gegner heranziehen.
- Antrieb und Mobilitätsmodul müssen zusammenpassen, z. B. Dash nur mit Beinen. Welche Kombinationen gelten, wird beim Balancing festgelegt.

## Kampfdesign

### Gegner

- Weniger Gegner, dafür interessanter: Gegner haben Rollen und wirken in Zusammenstellungen, statt nur über Masse zu drücken.
- **Standardmäßig kein Kontaktschaden.** Gegner greifen mit eigenen, angekündigten Angriffen an. Kontaktschaden ist eine Eigenschaft einzelner Gegnertypen (z. B. brennende Gegner), die man erkennbar nicht berühren darf.
- Je stärker die Gegner, desto schwerer sind ihre Angriffe vorherzusehen und desto gefährlicher sind sie. Dazu kommen Synergien zwischen Gegnern.
- Gegner können den Spieler körperlich blockieren, ohne Schaden zu verursachen.
- Angriffe sind in der Regel ausweichbar. Ausnahmen wie ein Hinterhalt dürfen vorkommen, aber nicht die Regel sein.
- Kein reines Geschicklichkeitsspiel wie Hades. Ob ein Kampf leicht oder schwer ist, entscheidet auch, ob der Build zu den Gegnern passt.

Grundgegner (Bit, Byte) und weitere Gegnerideen stehen in [enemies.md](enemies.md).

### Build gegen Gegner (Vorbild: Armored Core)

- Gegnertypen können bestimmte Spielweisen kontern, z. B. Gegner, die gegen Nahkampf stark sind, oder Gegner, die gegen Fernkampf stark sind.
- Ein einseitiger Build hat es gegen seinen Konter schwer. Das ist gewollt.
- Jeder Build soll aber eine Ausweichlösung haben, die weniger effektiv ist, aber das Überleben ermöglicht. Beispiel: Ein Nahkampf-Build hat einen Begleiter, der aus der Distanz schießt (Vorbild: der Pod in NieR:Automata).

### Defensive Werkzeuge

- Ausweichen über Bewegung und Mobilitätsmodul.
- Schild als einmaliges Verzeihen eines Treffers (siehe oben).
- Später Skills, die den Schild aufladen oder verstärken.

### Designregeln

- Keine zeitbegrenzten Buffs, die Hektik erzeugen (wie Schreine in Diablo oder Path of Exile).
- Zufall dient Entscheidungen im Run (Weg, Risiko, Beute), nicht dem Aufbau des Builds.
- Jeder echte Treffer soll spürbar sein. Nicht getroffen zu werden ist das zentrale Ziel im Kampf.
- Erkunden kostet keine eigene Ressource, sondern Risiko für Lebenspunkte und Module. Es bringt Möglichkeiten, keine Stärke.

## Verkabelung (Kernmechanik)

- Der Charakter hat Slots wie eine Platine. Module (Waffen, Effekte) kommen in die Slots und werden durch Verknüpfungen kombiniert.
- Feste Slots für Antrieb und Mobilitätsmodul kommen hinzu.
- Trigger verbinden Ereignisse mit Wirkungen, z. B. „Gegner durch Feuerball getötet → 5 Feuerbälle ab dessen Position“.
- Vorbild sind die Trigger- und Support-Systeme von Path of Exile, im Umfang aber deutlich reduziert. Thematisch umgesetzt als Kabel und Interrupts.
- Endlosschleifen aus Triggern sind erlaubt und gewollt, dürfen das Spiel aber nicht zum Absturz bringen.

## Minimale erste Version

- 3 Kampfmaps hintereinander, jede endet bei voller Fortschrittsleiste, danach endet der Run
- 1 Ausrüstungsslot, 1 Modul mit 1 Trigger
- Inventar, das beim Tod verloren geht, dazu ein Lager
- 1 Gegnertyp (Bit) mit angekündigtem Angriff

## Später

- Erkundbare Maps mit eigenem Levelgenerator und vorab platzierten Gegnern
- Kisten mit Minigame zum Öffnen (Vorbild: Stellar Blade)
- Crafting aus gefundenen Materialien (Verbrauchsgüter wie Heiltränke oder Teleport-Gegenstände, Basisversionen aus Fragmenten)
- Map-Modifikatoren (z. B. höhere Gegnerdichte gegen bessere Beute)
- Große Bosse als eigene Kämpfe, Bosse mit festen Beutetypen

## Offene Fragen

- Woraus besteht die Meta-Progression außer der Ausrüstung?
- Wie hoch ist die Chance auf Modulschaden, und hängt sie von der Höhe des Treffers ab?
- Welche Antriebe passen zu welchen Mobilitätsmodulen?
- Wird das Level als Knotenkarte oder als Räume mit Türen und Minimap dargestellt? Entscheidung in Meilenstein 10.
- Steuerung: Bleibt der Kampf vollständig automatisch, während Dinge ohne Schaden (Hacken, Dash, andere Mobilität) aktiv ausgelöst werden? Oder gibt es auch gezielte Kampfskills? Ziel ist eine Steuerung ohne Maus, die auch mit Controller funktioniert. Kandidat für das Anvisieren: automatische Auswahl des nächsten passenden Ziels in einem Kegel in Blickrichtung, mit Taste zum Durchschalten. Klärt sich erst, wenn Hacken und aktive Fähigkeiten spielbar sind.
