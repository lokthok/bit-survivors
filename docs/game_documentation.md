# Bit Survivors – Gesamtdokumentation

Ein Roguelike mit Extraction, bei dem der Build eine Platine ist, die der Spieler selbst verkabelt. Trainingsprojekt in Python und Pygame.

Dieses Dokument ist die Sammlung aller Ideen, Pläne und Entscheidungen und die vollständige Referenz des Projekts. Es liegt seit dem 11.12.2026 im Repo (`docs/game_documentation.md`), neben der knappen Arbeitsgrundlage `docs/architecture.md` und dem aktuellen Plan `docs/ROADMAP.md`. Den ausführlichen technischen Stand hält Abschnitt 30 fest; weicht etwas vom Code ab, gilt der Code.

Stand: 10.12.2026.

### Status der Einträge

|Markierung|Bedeutung|
|---|---|
|`[Umgesetzt]`|im Code vorhanden|
|`[Geplant]`|beschlossen, noch nicht umgesetzt|
|`[Idee]`|notiert, nicht entschieden|
|`[Verworfen]`|bewusst nicht mehr vorgesehen, bleibt zur Nachverfolgung stehen|

Eine Markierung an einer Überschrift gilt für den ganzen Abschnitt. Einträge darin, die davon abweichen, tragen eine eigene Markierung.

### Pflege dieses Dokuments: Nichts geht verloren

Dieses Dokument ist zugleich die Historie des Projekts. Jeder Gedanke, der hier einmal stand, bleibt auffindbar. Die Regeln gelten für jeden, der das Dokument bearbeitet, ausdrücklich auch für Claude.

1. **Nichts wird gelöscht.** Was aus dem Haupttext entfernt, umformuliert, zusammengefasst oder durch eine neue Fassung ersetzt wird, kommt vorher wörtlich ins Archiv (Teil VII, A), mit Nummer, Datum, Herkunft und Grund.
2. **Verworfenes bleibt sichtbar.** Eine verworfene Idee bleibt im Haupttext mit `[Verworfen]`, Grund und Nachfolger stehen. Wird sie beim Aufräumen doch entfernt, bleibt an ihrer Stelle ein Verweis auf die Archivnummer.
3. **Jede Überarbeitung bekommt einen Eintrag im Änderungsprotokoll** (Anhang B): Datum, Anlass (z. B. Besprechung), Entscheidungen, geänderte Abschnitte, Archivnummern.
4. **Entscheidungen tragen ein Datum** (Teil V), ab dem 09.12.2026. Ersetzte Entscheidungen bleiben stehen und verweisen auf ihre Nachfolger.
5. **Prüfung vor dem Übernehmen einer neuen Fassung:** Jede Zeile der vorigen Fassung steht entweder in der neuen Fassung oder im Archiv. Claude prüft das maschinell gegen die vorige Fassung, bevor eine neue Fassung abgegeben wird.
6. **Ideen aus anderen Quellen** (Roadmap, Repo-Dateien, Gespräche) kommen hierher, bevor sie dort gestrichen werden. Was dort schon verloren gegangen ist und wiedergefunden wird, steht in Teil VII, B.
7. **Backlog nur hier.** Die Roadmap im Repo enthält nur, was aktuell geplant ist. Alles andere steht im Backlog (Teil VIII) und wird erst in die Roadmap geholt, wenn es drankommt. Claude liest dieses Dokument nur, wenn es ausdrücklich angehängt oder genannt wird oder beim Tagesabschluss, und dann nur die betroffenen Stellen; zu viel Planung im Arbeitskontext schadet der Arbeit am aktuellen Schritt.
8. **Stand-Angaben sind Momentaufnahmen.** Ein Abschnitt mit Datum (z. B. „Stand 09.12.2026“) beschreibt den Zustand an diesem Tag. Ist der Code inzwischen weiter, ist das der normale Lauf der Dinge: Es gilt der Code, und der Abschnitt wird bei Gelegenheit nachgezogen.

## Inhalt

- **Teil I – Spielkonzept:** 1 Grundidee · 2 Thema · 3 Spielablauf · 4 Fortbewegung · 5 Kampfdesign · 6 Buildbau: Verkabelung · 7 Ausbaustufen · 8 Offene Fragen zum Konzept
- **Teil II – Gegner:** 9 Verhalten und Grundgegner · 10 Gegnerideen · 11 Spawning und Wellen · 12 Schaden und Treffer
- **Teil III – Waffen:** 13 Grundprinzip · 14 Bausteine eines Angriffs · 15 Mechaniktypen · 16 Projektile · 17 Bewegungsangriffe · 18 Gegnerwaffen und KI · 19 Zielauswahl · 20 Statuseffekte · 21 Minions · 22 Waffenideen · 23 Parieren · 24 Offene Fragen zu Waffen
- **Teil IV – Darstellung, Sound und Technik:** 25 Darstellung und Effekte · 26 Sound und Musik · 27 Geplante Architektur · 28 Weitere technische Vorhaben · 29 Klassendiagramm (Ziel) · 30 Technischer Stand
- **Teil V – Entscheidungen**
- **Teil VI – Ideenspeicher aus dem frühen Entwurf**
- **Teil VII – Archiv:** A Archivierte Fassungen · B Aus der Git-Historie geborgen
- **Teil VIII – Backlog:** alles, was nicht aktuell geplant ist
- **Anhang A:** Einrichtung und Start · **Anhang B:** Änderungsprotokoll
- **Ergänzt am 09.12.2026:** Teil VII, C Aus Gesprächen geborgen · Anhang C Arbeitsweise (steht vor Anhang B, weil das Protokoll immer am Ende bleibt)

---

# Teil I – Spielkonzept

## 1. Grundidee `[Geplant]`

Bit Survivors ist ein Roguelike mit Extraction, gespielt in Runs, mit der Progression eines Action-RPGs nach dem Vorbild von Path of Exile. Der Spieler dringt in Runs in Bereiche des alten Netzes ein, in denen er noch nicht war, um bessere Ausrüstung zu erbeuten. Ein Run führt durch mehrere Räume bis zum Ziel; wer unterwegs etwas Gutes findet, kann den Run vorzeitig verlassen. Der Charakter wird über Ausrüstung dauerhaft aufgebaut, und jeder Run prüft, ob der Build gut genug ist.

Begonnen hat das Projekt als Survivors-like. Das Genre ist inzwischen Roguelike-Extraction statt Survivors-like, der Name ist geblieben. Vom Survivors-like bleibt der Kampf: Die Waffen feuern automatisch, der Spieler steuert die Bewegung. Massen an Gegnern sind aber nicht mehr der Normalfall, sondern eine Raumvariante unter vielen. Der Reiz liegt in der Abwechslung der Räume. Statt einer einzigen Spielschleife, wie sie die reinen Kämpfe in Slay the Spire haben, kann jeder Raum eine eigene Aufgabe stellen, und Optik und Ablauf lassen sich pro Raumtyp frei gestalten.

Abgrenzung zu Vampire Survivors: Der Build entsteht nicht zufällig während eines Runs, und Rerolls oder Bannen sind nicht nötig, um ihn zu erzwingen. Er wird zwischen den Runs gezielt zusammengestellt und durch Beute verbessert.

## 2. Thema `[Geplant]`

- Der Spieler ist ein Hacker, der mit einem virtuellen Abbild in alte Netze eindringt, in das, was vom früheren Internet übrig ist (Vorbilder: Shadowrun, die Blackwall aus Cyberpunk). Das passt zur Optik: ein glatter, moderner Spieler in einer bewusst pixeligen Welt.
- Ein Run ist ein Einbruch in ein Zielsystem. Jeder Raum des Levels ist ein Subsystem davor, durch das man sich hackt. Der Hauptausgang ist das Zielsystem selbst, dort liegen das Missionsziel und die wichtigste Beute.
- Die Abwehr eines Systems heißt ICE (Intrusion Countermeasures Electronics, Begriff aus William Gibsons _Neuromancer_, von Shadowrun übernommen). Bits, Bytes und alle weiteren Gegner sind ICE, das Zielsystem wird von schwarzem ICE geschützt.
- Beute ist nichts Physisches, sondern Softwarefragmente und alte Hacks: Code, den keiner mehr ganz versteht, der aber funktioniert. Das begründet mehrere Mechaniken:
    - **Seltenheit:** Je älter und unverstandener ein Fragment ist, desto stärker ist es.
    - **Zusatzeffekte:** Nebenwirkungen von Code, den niemand mehr durchschaut.
    - **Fragmente im sicheren Slot:** Aus Bruchstücken eines Hacks lässt sich seine Basisversion wiederherstellen.
    - **Endlosschleifen bei der Verkabelung:** erlaubt, weil man die Hacks nicht ganz unter Kontrolle hat.

### Zielsystem statt klassischem Boss `[Idee]`

- Der Boss am Hauptausgang ist kein besonderer Gegner, sondern ein Raum mit eigener Siegbedingung. Möglich sind ein klassischer Gegner mit Lebensbalken, eine Bullet Hell, die man überleben muss, eine reine Ausweich- oder Geschicklichkeitspassage oder ein wechselndes Rätsel unter Zeitdruck mit zusätzlichen Gimmicks.
- Der letzte Kampf soll Abwechslung bringen und nicht immer nur darin bestehen, mit den Waffen draufzuhalten.
- Technische Voraussetzung: Die Siegbedingung eines Raums ist austauschbar statt fest „X Kills“. Ein neuer Bosstyp kostet dann nur seine eigene Mechanik und nicht jedes Mal ein eigenes kleines Projekt. Baut auf den Raumtypen mit eigener Siegbedingung auf (Überlebensraum, Fallenraum).

## 3. Spielablauf

### Run und Level `[Geplant]`

- Ein Run führt durch ein Level aus mehreren kurzen Räumen, die mit Abzweigungen verbunden sind. Technisch ist das Level ein Graph aus Räumen.
- Wie das Level dargestellt wird, ist noch offen: als Knotenkarte, auf der man den nächsten Raum wählt (Vorbild: Slay the Spire), oder als Räume mit Türen und Minimap (Vorbild: The Binding of Isaac). Entschieden wird, wenn das Level aus Räumen gebaut wird.
- Am Ende des Levels steht der Boss. Er ist der Hauptausgang und zugleich die wichtigste Quelle für Beute.
- `[Verworfen]` Kein garantierter Boss, vielleicht gar keiner (Brainstorming vom 02.12.2026, Vorbild für die Raumfolge: Kampf, Kampf, Pause, Kampf, Boss wie in den Digimon-Taschenspielen). _Ersetzt durch den Boss als Hauptausgang._ Aus dem Gespräch vom 02.12.2026, siehe Teil VII, C.
- Nebel des Krieges: Welcher Raum welchen Typ hat, ist erst sichtbar, wenn er entdeckt ist.
- Besuchte Räume bleiben begehbar, z. B. um zu einem früher entdeckten Tresor zurückzukehren. Damit der Rückweg durch leere Räume keine tote Zeit wird, wählt man das Ziel auf der Karte bzw. Minimap und wird direkt hinteleportiert, oder der Charakter fährt automatisch und stark beschleunigt dorthin.
- `[Idee]` Bonus für eine Map ohne erlittenen Schaden, z. B. mehr Währung.
- `[Idee]` Seltene Sonderereignisse wie besondere Schatzkisten oder fliehende Beutegegner (Vorbild: Loot Goblins in Diablo). Sie sind der typische Anlass, einen Fund über Tresor oder sicheren Slot retten zu wollen.

### Raumtypen im Level

Der Raumtyp ist erst sichtbar, wenn der Raum entdeckt ist. Vorab bekannt ist höchstens das Gebiet und was dort allgemein zu erwarten ist (siehe Vorbereitung und Risiko in Abschnitt 5).

|Raum|Zweck|Status|
|---|---|---|
|Kampf|Map mit einer Zusammenstellung von Gegnern|Geplant|
|Rast|Lebenspunkte auffüllen oder ein beschädigtes Modul reparieren|Geplant|
|Tresor|ein Gegenstand kann nach Hause geschickt werden|Geplant|
|Händler|verkauft gegen Währung aus dem Run, z. B. Tresor-Marken und Schlüsselkarten|Geplant|
|Nebenausgang|sehr selten, Run ohne Verluste verlassen|Geplant|
|Boss|Hauptausgang|Geplant|
|Überleben|Wellen über eine feste Zeit, im Stil eines Survivors-like|Idee|
|Puzzle|Rätsel statt Kampf|Idee|
|Schleichen|Sicherheitssysteme wie Kameras und Geschütze mit Sichtkegeln umgehen, zerstören oder hacken|Idee|
|Zerfall|Der Raum zerlegt sich laufend, der Spieler muss flüchten|Idee|
|Minigame|eigene kleine Spielregeln|Idee|
|später|Ereignis, Miniboss, erkundbare Map|Idee|

### Maps und Fortschrittsleiste `[Geplant]`

- Innerhalb eines Runs gibt es keine Erfahrungspunkte zum Aufleveln wie in einem Survivors-like. Die Leiste zeigt den Fortschritt der aktuellen Map. Erfahrung für das Spielerlevel gibt es trotzdem, siehe Level und Zugriffsebene.
- Steht sie auf 100 %, ist die Map geschafft und der Spieler kann sie verlassen.
- Fortschritt je nach Map:
    - **Kampfraum:** Fortschritt über Kills. Die benötigte Zahl steht vorher fest.
    - `[Idee]` **Überlebensraum:** Fortschritt über Zeit.
    - `[Idee]` **Fallenraum:** nur ausweichen, z. B. Blitze, keine Gegner. Fortschritt über Zeit, jeder Treffer setzt den Timer zurück (z. B. +10 s).
    - später **erkundbare Map** mit vorab platzierten Gegnern und einem Ausgang, der erreicht werden muss.
- `[Idee]` Erster Schritt für den Kampfraum: Es spawnt eine feste Zahl an Gegnern (z. B. 20), die Map ist geschafft, wenn alle getötet sind. Geborgen, siehe Teil VII, B-05.
- `[Idee]` Spielzustände Kampf, Map geschafft und Game Over (Game Over als Zustand statt Programmende); HUD mit Fortschrittsleiste, Kill-Zähler und Zeit, die Lebensanzeige sitzt im Spieler. Game Over wurde am 04.12.2026 aus der Roadmap gestrichen, der Grund ist nicht festgehalten. Geborgen, siehe Teil VII, B-05.
- `[Idee]` Levelthemen mit eigener Struktur für Ränder und Wände. Geborgen, siehe Teil VII, B-08.
- `[Geplant]` Maps von Hand gestalten: Den Boden aus Zeichen selbst zeichnen (Striche, Pipes und ähnliche Zeichen passend zur Ästhetik) statt nur ein zufälliges Raster. Erster Anwendungsfall sind die Bereiche des Testraums. Gegner an festen Zellen einer Map zu platzieren ist `[Umgesetzt]` (`place_enemies`).

### Optionale Räume und Schlüsselkarten `[Geplant]`

- Der Hauptweg zum Boss ist immer offen.
- Optionale Räume (zusätzliche Kampfräume mit Beute, Tresor, Händler, Nebenausgang) sind als solche markiert und lassen sich nur mit einer **Schlüsselkarte** öffnen. Schlüsselkarten droppen von Gegnern oder liegen in Räumen und werden beim Öffnen verbraucht.
- Eine eigene Ressource für die Bewegung im Level gibt es nicht. Das Risiko beim Erkunden tragen die Lebenspunkte: Sie regenerieren nicht, und jeder zusätzliche Kampfraum kann Lebenspunkte und Module kosten. Erkunden ist damit eine Wette.

### Währung `[Geplant]`

- Währung existiert nur innerhalb eines Runs. Außerhalb der Runs wird nicht mit Geld gehandelt.
- Ausgegeben wird sie am Tresor und beim Händler.
- Ein Gegenstand kann einen Startbetrag für den nächsten Run mitgeben. Nur so wird Währung indirekt aus einem Run hinausgetragen.

### Schild, Lebenspunkte und Modulschaden `[Geplant]`

Lebenspunkte des Spielers mit Anzeige im Sechseck sind `[Umgesetzt]`, Schild und Modulschaden fehlen noch. `[Verworfen]` Kurze Unverwundbarkeit nach einem Treffer: am 10.12.2026 entfernt, jeder Treffer zählt (Vorbild Dark Souls: Unverwundbarkeit nur in bestimmten Zuständen wie einer Animation, nicht nach jedem Treffer). Ein gezielter Zustand „kann keinen Schaden nehmen“ für kurze Zeit bleibt möglich. Archiv A-014.

- **Schild:** fängt genau einen Treffer ab. Er lädt sich wieder auf, wenn der Spieler eine Zeit lang (z. B. 5 s) nicht getroffen wird. Ein Treffer auf den Schild verursacht keinen Schaden an Lebenspunkten oder Modulen. Später können Skills den Schild auf Knopfdruck aufladen oder verstärken.
- **Lebenspunkte** stehen für die Integrität der Hardware. Sie regenerieren nicht passiv und bleiben über alle Maps eines Runs erhalten. Aufgefüllt werden sie nur an Rastplätzen.
- **Modulschaden:** Bei jedem echten Treffer (nicht Schild) besteht die Chance, dass ein ausgerüstetes Modul beschädigt wird. Ein beschädigtes Modul arbeitet für den Rest des Runs schwächer (z. B. halbe Feuerrate, halber Schaden) oder gar nicht.
- Modulschaden gilt nur im laufenden Run und wird am Rastplatz repariert, als Alternative zum Heilen.
- Zu viel Schaden insgesamt führt zum Tod.
- `[Idee]` Mehrere Schildpunkte statt eines einzigen, etwa für einen Build, der viel einsteckt.
- `[Idee]` Modulschaden vorhersehbar statt als Zufallschance, etwa erst ab dem dritten Treffer in einem Raum. Sonst fühlt sich ein verlorener Run wie Würfelpech an statt wie ein eigener Fehler. Vorschlag aus der Durchsicht des Konzepts, nicht entschieden. Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.
- Die Abwärtsspirale (beschädigt → schwächer → öfter getroffen) ist gewollt, siehe Vorbereitung und Risiko in Abschnitt 5.

### Extraction und Ausgänge `[Geplant]`

- **Ausgerüstete** Gegenstände sind sicher und bleiben auch beim Tod erhalten.
- Unterwegs gefundene Beute liegt im **Inventar**. Sie kann während des Runs nicht angelegt werden.
- Der Run hat ein festes Ziel: den Boss besiegen oder einen Nebenausgang erreichen. Ein Run lässt sich nicht beliebig zwischendurch beenden.

Mögliche Enden eines Runs, vom besten zum schlechtesten:

1. **Boss besiegt oder Nebenausgang erreicht:** Das gesamte Inventar kommt ins Lager, beim Boss zusätzlich seine Beute.
2. **Tresor:** Genau ein Gegenstand wurde unterwegs vollständig gesichert.
3. **Tod:** Das Inventar geht verloren. Nur der sichere Slot liefert Fragmente.

### Tresor `[Geplant]`

- In einem Tresorraum kann genau ein Gegenstand aus dem Inventar ins Lager geschickt werden, vollständig mit allen Zusatzeffekten.
- Voraussetzung ist eine **Marke**. Sie droppt zufällig von Gegnern oder ist gelegentlich beim Händler zu kaufen.
- Das Verschicken kostet zusätzlich viel Währung, auch im späteren Spielverlauf.
- Tresorräume erscheinen zufällig im Level und sind nicht garantiert.
- Marken verfallen am Ende des Runs und lassen sich nicht ansammeln.
- Ziel: Findet der Spieler eine Marke und einen wertvollen Gegenstand, steuert er bewusst einen Tresorraum an. Dafür muss einer auf dem verbleibenden Weg liegen oder schon entdeckt sein, notfalls läuft er zurück.

### Sicherer Slot (Vorbild: Arc Raiders) `[Geplant]`

- Ein Inventarplatz, dessen Inhalt beim Tod nicht vollständig verloren geht.
- Der Gegenstand wird dabei zerstört. Gerettet werden nur **Fragmente**, je nach Seltenheit z. B. ein Drittel bis ein Zehntel.
- Aus genug Fragmenten lässt sich ausschließlich die **Basisversion** des Gegenstands herstellen, ohne Zusatzeffekte.
- Zweck: Ein geplanter Build lässt sich in seiner Grundform zuverlässig zusammenbauen und spielen. Für den vollen Ausbau mit Zusatzeffekten braucht es Boss, Nebenausgang oder Tresor.

### Stärke und Progression `[Geplant]`

- Die Stärke kommt aus der mitgebrachten Ausrüstung. Innerhalb eines Runs gibt es vorerst keine Boni.
- Über die Runs hinweg steigen Level (Zugriffsebene) und Karma. Das Level schaltet Gebiete und Module frei, siehe unten.
- Stärker wird der Spieler zwischen den Runs, indem er neue Beute anlegt. Die Runs sind kurz, damit diese Schleife schnell läuft.
- Die Schwierigkeit hängt von der Wahl des Levels und der Räume ab und nicht von einem Machtzuwachs im Run.
- `[Idee]` Option für später: vorübergehende Run-Boni als eigener Raumtyp (Ereignis mit Auswahl), falls sich Runs zu flach anfühlen.
- `[Idee]` Talentbaum mit Skills als weitere langfristige Leiste. Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.
- `[Idee]` Module trainieren: Erfahrung pro Modultyp mit kleinen Boni und langen Leisten (Vorbild: Waffenskills in WoW Classic). René war sich unsicher, wie das ohne bloßes Stärkerwerden der Module funktioniert. Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.
- `[Idee]` Eine mitlernende KI als eigene Leiste, etwa am Begleiter statt am Spielerlevel. Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.

### Beute und Inventar `[Geplant]`

- Es fällt wenig Beute, aber jeder Fund ist eine Überlegung wert. Ein Beutefilter wie in Path of Exile soll gar nicht nötig sein.
- Der Spieler nimmt im Run nur mit, was er gebrauchen kann: Module für Upgrades, Spender zum Verschmelzen, Module für andere Builds und Loadouts. Den Rest lässt er liegen.
- `[Idee]` Das Inventar im Run ist knapp, im Setting als Bandbreite oder Speicher. Jedes Aufheben wird dadurch zur Entscheidung (Vorbild: Extraction-Spiele wie Arc Raiders).
- Crafting-Materialien sind vorerst nicht vorgesehen. Offen ist, ob es eine Währung außerhalb der Runs geben soll, für die man Beute verkauft. Bisher ist keine gute Lösung gefunden.

### Hub `[Geplant]`

Zwischen den Runs ist der Spieler in einem Hub, seiner Basis. Dort:

- wählt er Gebiet und Level für den nächsten Run und stellt sein Loadout zusammen,
- verbessert er Module (Verschmelzen),
- verwaltet er Lager und Inventar,
- sieht er Archiv, Erfolge und Statistiken an,
- lebt sein Haustier (siehe Datenwurm).

#### Archiv `[Geplant]`

- Ein Album aller Module, das man über das Spiel hinweg vervollständigt.
- Ein Modul kommt ins Archiv, indem man es zur Analyse abgibt. Das Exemplar wird dabei aufgelöst und eingetragen.
- Das ist eine bewusste Handlung, soll aber nicht nerven: eine einzige kleine Interaktion, z. B. alle neuen Module mit einem Knopf zur Analyse geben, statt jedes einzeln.
- Jeder Eintrag zeigt das Modul mit kurzer Beschreibung und Herkunft.

#### Datenwurm `[Idee]`

- Ein kleines Wesen im Hub, etwa ein Wurm oder Virus, das herumläuft (Vorbild: Tamagotchi).
- Es frisst Module, die man nicht mehr braucht. Je nachdem, was es frisst, verändert sich sein Aussehen, z. B. die Farbe nach Qualität und die Form nach Modultyp.
- Rein kosmetisch, ohne Einfluss auf die Stärke. Lässt sich später beliebig ausbauen.

#### Erfolge `[Idee]`

Erfolge für besondere Leistungen und Meilensteine, im Hub einsehbar.

#### Statistiken `[Geplant]`

- So detailliert wie möglich (Vorbild: der Statistik-Reiter in WoW). Beispiele: Spielzeit, abgegebene Schüsse, Tode insgesamt und pro Gebiet oder Level, getötete Gegner pro Typ, erlittener und verursachter Schaden, Merges mit Erfolg und Misserfolg.
- Reizvoll ist vor allem der Blick nach langer Zeit zurück.
- Technisch ein eigenes Modul, das mitschreibt. Mit dem geplanten Event Bus meldet es sich einfach für die Ereignisse an (z. B. `enemy_killed`, `player_damaged`) und zählt mit; die Spiellogik muss davon nichts wissen. Zähler kosten kaum Leistung, gespeichert wird zwischen den Runs.

#### Weitere Ideen für überflüssige Module `[Idee]`

Ohne Einfluss auf Stärke oder Progression:

- **`/dev/null`:** ein schwarzes Loch im Hub, in das man Module wirft. Ein Zähler zeigt, wie viele Bytes schon gelöscht wurden; bei bestimmten Ständen passiert etwas Albernes, etwa „/dev/null ist voll“.
- **Stack Overflow:** Überflüssige Module werden zu einem Turm gestapelt, der irgendwann überläuft und einstürzt.
- **Mining-Rig:** Module werden verheizt, um ein Krypto-Rig zu betreiben, das nichts Brauchbares schürft, sondern nur Wärme, Lärm und eine nutzlose, steigende Zahl erzeugt.
- **Sandbox:** Ein Modul vor dem Wegwerfen an Testpuppen ausprobieren. Als einzige dieser Ideen auch spielerisch nützlich, weil man sieht, ob ein Modul doch zu einem Build oder Loadout passt.

### Level und Zugriffsebene `[Geplant]`

- Der Spieler hat ein Level, das über alle Runs hinweg wächst. Im Setting ist es seine **Zugriffsebene**: Ein Hacker arbeitet sich von Gast über Benutzer und Admin bis Root hoch.
- Gebiete sind in Bereichen von 5 Leveln gestaffelt. Ein Gebiet lässt den Spieler erst hinein, wenn seine Zugriffsebene reicht. Mit Level 35 betritt er das 35er-Gebiet und kann dort bis Level 40 aufsteigen.
- Erfahrung gibt es nur im Gebiet des eigenen Bereichs. Mit Level 40 bringt das 35er-Gebiet keine Erfahrung mehr; weiter geht es nur im 40er-Gebiet. Unendliches Grinden ist damit ausgeschlossen, und jeder Bereich bleibt eine überschaubare Herausforderung.
- Beute gibt es in einem Gebiet unter dem eigenen Level weiterhin. Wer im nächsten Gebiet noch zu schwach ist, kann im alten Gebiet fehlende Module nachholen, etwa ein Modul, das noch auf Stufe 25 oder 30 steht. Er kann auch versuchen, schwächer ausgerüstet schon im nächsten Gebiet zu bestehen und dort bessere Module zu finden.
- Beim Tod geht Erfahrung verloren (Vorbild: Diablo 2), aber nie unter den letzten Checkpoint. Checkpoints liegen an den Grenzen der Bereiche, also alle 5 Level. Der Spieler arbeitet sich jeweils bis zum nächsten Checkpoint vor.
- Module haben eine Voraussetzung an die Zugriffsebene („benötigt Zugriffsebene 40“). Diese Voraussetzungen reichen höchstens bis etwa Level 50.
- Danach steigt das Level immer langsamer. Die letzten rund 20 Level bis 99 oder 100 dauern sehr lange und bringen nur noch wenig. Am Level sieht man dann vor allem, wie lange jemand schon spielt (Vorbild: Diablo 2).
- Das Level gleicht schlechte Vorbereitung nicht aus: Die Stärke kommt weiterhin aus der Ausrüstung, das Level schaltet sie frei.

### Karma `[Geplant]`

- Eine zweite Leiste neben dem Level (Vorbild: Karma aus Shadowrun), für den Ruf in der Szene.
- Karma schaltet Kosmetik frei und vielleicht späte Komfortfunktionen.
- Regel für Komfortfunktionen: Sie werden freigeschaltet, bevor der Inhalt beginnt, in dem sie nützen, nicht danach. Sonst fühlt sich die Freischaltung an wie etwas, das zu spät kommt, nachdem man lange ohne sie spielen musste.

### Hackergruppen `[Idee]`

- Der Spieler kann zu Beginn oder unterwegs einer Hackergruppe beitreten. Die Gruppen sind die Fraktionen des Spiels, mit eigenem Ruf (Vorbild: Reputation in WoW).
- Jede Gruppe verstärkt bestimmte Build-Typen. Wer einen DoT-Build voll ausreizen will, braucht die Gruppe, die DoT-Builds verbessert; ohne sie fehlen ihm Boni.
- Gruppenboni haben Vorteile und Nachteile. Man kann neutral spielen oder mit dem Beitritt voll auf eine Richtung setzen.
- Die Gruppe ist eine langfristige Festlegung, die Loadouts wechseln pro Expedition. Wer für ein Gebiet einen anderen Build braucht, spielt ihn ohne Gruppenbonus. Offen ist, ob und zu welchem Preis man die Gruppe wechseln kann.
- Offen ist auch, was die Zugehörigkeit außer den Build-Boni noch bringt und wie Gruppen freigeschaltet werden.

### Charakterwerte `[Idee]`

Werte, die über Ausrüstung, Level und Gruppen verändert werden können:

- Lebenspunkte
- Bewegungstempo
- Angriffstempo
- Crit-Chance und Crit-Schaden
- Schaden, getrennt nach Nahkampf und Fernkampf möglich
- Abklingzeit
- Projektilgeschwindigkeit
- Wirkdauer von Effekten
- Reichweite
- Rüstung und Resistenzen
- Glück für bessere Beute
- Aufsammelradius (vor allem Komfort, kaum Einfluss auf den Kampf)
- Schildaufladung
- Robustheit der Module: geringere Chance auf Modulschaden. Ein Wert, mit dem man gezielt gegen die Abwärtsspirale spielen kann, ohne sie abzuschaffen.

`[Geplant]` Der **Wirkradius** ist kein allgemeiner Charakterwert, sondern wird nur über Module verändert. In Survivors-likes ist der Radius meist der stärkste Wert, weil er mit der Zahl der getroffenen Gegner wächst und bei vielen Gegnern stärker skaliert als Schaden.

### Qualitätsstufen `[Geplant]`

Module haben eine Qualitätsstufe, von häufig nach selten: Common, Uncommon, Rare, Epic, Legendary (Vorbild: WoW). Die Qualität bestimmt unter anderem die Chance, dass ein Merge scheitert (siehe Verschmelzen).

### Verschmelzen (Merge) `[Geplant]`

Ein Modul wird verbessert, indem man ein zweites Exemplar desselben Moduls opfert und dessen Eigenschaften auf das eigene überträgt.

- **Warum:** Doppelte Funde behalten ihren Wert. Jedes weitere Exemplar eines Moduls ist ein möglicher Spender. Das passt zur Extraction: Ein Spender nützt nur, wenn er lebend nach Hause kommt, also lohnt es sich, auch Duplikate über Tresor oder Boss zu sichern.
- **Im Setting:** ein Merge wie in Git. Man übernimmt eine Eigenschaft aus einem anderen Stand des Codes. Scheitert er, ist das ein Merge-Konflikt.
- **Nur gleiche Module:** Spender und Ziel sind dasselbe Modul mit derselben Stufe. Ein 30er-Modul lässt sich nur mit einem 30er-Modul verbessern; ein 35er-Exemplar verbessert kein 40er. Die Obergrenze bleibt an das Modul gebunden.
- **Ein Schritt pro Merge:** Hat der Spender bei einer Eigenschaft einen höheren Wert als das Ziel, steigt der Wert des Ziels um genau eine Stufe, nicht auf den Wert des Spenders. Beispiel bei 5 bis 10 % in ganzen Prozent: Ziel 6 %, Spender 8 % → Ziel 7 %, der Rest verfällt. Für 8 % braucht es einen weiteren Spender mit mindestens 8 %. Ein Spender mit gleichem oder niedrigerem Wert bringt bei dieser Eigenschaft nichts. Von 5 % auf 10 % sind es also immer genau 5 Merges, die Zahl ist vorab klar.
- **Taktik:** Ein Spender mit hohem Wert ist wertvoller als einer knapp über dem eigenen Wert, weil er auch nach mehreren Schritten noch nützt. Ein 7-%-Spender ist ab 7 % wertlos, ein 10-%-Spender bleibt bis zum Maximum brauchbar. Sinnvoll ist deshalb, niedrige Spender zuerst zu verbrauchen und hohe aufzuheben.
- **Tempo:** Wie lange das Perfektionieren dauert, hängt von der Zahl der Stufen ab, in denen ein Wert gewürfelt wird, und von der Scheiterchance.
- **Scheitern:** Jeder Merge kann scheitern. Die Chance lässt sich nicht beeinflussen und hängt nur von der Qualität ab, z. B. Common 0 %, Uncommon 5 bis 10 %, steigend bis Legendary etwa 50 %. Die genauen Werte sind Balancing. Scheitert ein Merge, geht nur der Spender verloren, nie das Modul, das man trägt. Es gibt keine Strafe darüber hinaus.
- **Verlangsamung:** Je besser die Qualität, desto langsamer das Perfektionieren. Ein Legendary ist schon ohne Maximalwerte sehr stark; wer es oft genug findet, kann es langfristig trotzdem perfektionieren.
- `[Idee]` Seltene Gegenstände, etwa aus Events, garantieren, dass ein Merge gelingt. Das ist die einzige Ausnahme von der festen Scheiterchance.
- `[Verworfen]` Zusätzliche Spender oder Fragmente erhöhen die Erfolgschance. Vorläufig verworfen, weil die Scheiterchance fest bleiben soll; kann später wieder aufgegriffen werden.
- `[Verworfen]` Compiler-Cache: Jeder gescheiterte Merge erhöht die Chance beim nächsten. Verworfen als typische Gacha-Mechanik.

### Legacy-Versionen `[Idee]`

Neben der normalen Version eines Moduls gibt es eine deutlich stärkere Version desselben Moduls mit höheren Werten (Vorbild: uralte Gegenstände in Diablo 3). Im Setting ist das besonders alter Legacy-Code, passend zur Regel, dass ältere Fragmente stärker sind.

- In Diablo 3 hatte jeder Fund und jedes Herstellen eine Chance auf die uralte Version. Das machte Spaß, hatte aber einen Nachteil: Beim Herstellen zählte nur noch die uralte Version, die Grundversion war von Anfang an wertlos.
- Offen ist, ob Legacy-Versionen immer eine Chance haben oder erst mit dem Endgame-Sprung kommen. Wird geklärt, wenn es so weit ist.

### Neu kompilieren `[Idee]`

Alternative zum Verschmelzen, nicht entschieden. Beide Ideen liegen nebeneinander.

- Eine Möglichkeit, Währung oder Ressourcen loszuwerden, wenn sonst nichts mehr gebraucht wird (Vorbild: Kadala in Diablo 3).
- Neu gewürfelt wird nur der Wert einer Eigenschaft innerhalb ihres Bereichs, z. B. 7 % statt 5 % bei „5 bis 10 %“, nicht welche Eigenschaft ein Modul hat. Der Build bleibt geplant, Zufall betrifft nur die letzten Prozente.
- Ein Wert kann nur steigen oder gleich bleiben. Das Ergebnis ist also „Wert erhöht“ oder „kein Glück“; eine Auswahl zwischen altem und neuem Wert ist überflüssig. Es gibt keine Bestrafung wie Zerstörung oder Verschlechterung (bewusst anders als bei Black Desert).
- Im Setting: Das Modul wird neu kompiliert, in der Hoffnung, dass der Compiler diesmal besser optimiert.
- Ideen, damit es mehr ist als ein einzelner Knopfdruck:
    - Der Kompiliervorgang läuft sichtbar ab, mit durchlaufendem Compiler-Log und einer Leiste, die sich füllt.
    - `[Verworfen]` Fehlversuche füllen einen Compiler-Cache. Mit jedem Fehlversuch steigt die Chance beim nächsten Versuch, bis ein Erfolg garantiert ist. Verworfen als typische Gacha-Mechanik.
    - Die Kosten steigen, je näher der Wert am Maximum liegt.
    - Ein Modul mit dem höchstmöglichen Wert bekommt eine sichtbare Markierung als vollständig optimiert.

### Endgame-Sprung `[Idee]`

Für eine Erweiterung nach dem fertigen Spiel: ein Sprung in eine höhere Stufe, in der sich grundlegende Dinge ändern, Schaden und Gegner deutlich stärker werden und noch bessere Ausrüstung wartet (Vorbild: Master Rank in Monster Hunter).

## 4. Fortbewegung

- `[Umgesetzt]` **Grundbewegung:** WASD mit Diagonalen. Mehr gehört nicht zur Grundsteuerung, auch kein Dash.
- `[Geplant]` **Antrieb** als Ausrüstung, bestimmt das Fahrverhalten:
    - Beine: normales Laufen.
    - Räder bzw. Rollen.
    - Ketten: Panzersteuerung (W/S vor und zurück, A/D drehen).
    - Schweben: rutscht mit Trägheit wie ein Airhockey-Puck, keine scharfen Kurven, dafür immun gegen Bodeneffekte.
- `[Geplant]` **Mobilitätsmodul** in einem eigenen festen Slot, auf Tastendruck: Dash, kurzer Teleport, Geschwindigkeitsschub, Ansturm auf einen Gegner, Enterhaken, Gegner heranziehen.
- Antrieb und Mobilitätsmodul müssen zusammenpassen, z. B. Dash nur mit Beinen. Welche Kombinationen gelten, wird beim Balancing festgelegt.

## 5. Kampfdesign

### Gegner im Kampf `[Geplant]`

- Weniger Gegner, dafür interessanter: Gegner haben Rollen und wirken in Zusammenstellungen, statt nur über Masse zu drücken.
- **Standardmäßig kein Kontaktschaden.** Gegner greifen mit eigenen, angekündigten Angriffen an. Kontaktschaden ist eine Eigenschaft einzelner Gegnertypen (z. B. brennende Gegner), die man erkennbar nicht berühren darf.
- Je stärker die Gegner, desto schwerer sind ihre Angriffe vorherzusehen und desto gefährlicher sind sie. Dazu kommen Synergien zwischen Gegnern.
- Gegner können den Spieler körperlich blockieren, ohne Schaden zu verursachen.
- Angriffe sind in der Regel ausweichbar. Ausnahmen wie ein Hinterhalt dürfen vorkommen, aber nicht die Regel sein.
- Kein reines Geschicklichkeitsspiel wie Hades. Ob ein Kampf leicht oder schwer ist, entscheidet auch, ob der Build zu den Gegnern passt.

### Build gegen Gegner (Vorbild: Armored Core) `[Geplant]`

- Gegnertypen können bestimmte Spielweisen kontern, z. B. Gegner, die gegen Nahkampf stark sind, oder Gegner, die gegen Fernkampf stark sind.
- Ein einseitiger Build hat es gegen seinen Konter schwer. Das ist gewollt.
- Jeder Build soll aber eine Ausweichlösung haben, die weniger effektiv ist, aber das Überleben ermöglicht. Beispiel: Ein Nahkampf-Build hat einen Begleiter, der aus der Distanz schießt (Vorbild: der Pod in NieR:Automata).

### Defensive Werkzeuge `[Geplant]`

- Ausweichen über Bewegung und Mobilitätsmodul.
- Schild als einmaliges Verzeihen eines Treffers.
- Später Skills, die den Schild aufladen oder verstärken.

### Vorbereitung und Risiko `[Geplant]`

- Ein Run ist eine Expedition. Wer schlecht vorbereitet ist oder unterwegs Fehler macht, trägt die Folgen bis zum Ende des Runs. Das Spiel gleicht Fehler nicht aus. Wer am ersten Tag einer Campingwoche sein Werkzeug verliert, hat eine schlechte Woche; wer in Dark Souls auf dem Weg vom Leuchtfeuer alle Estus-Flakons verbraucht, kann direkt umkehren.
- Die Abwärtsspirale aus nicht regenerierenden Lebenspunkten und Modulschaden ist deshalb gewollt. Ein Run darf auch einfach schlecht laufen, wie in The Binding of Isaac.
- Das Gegengewicht ist die Vorbereitung. Vorab ist bekannt, welches Gebiet man betritt und was dort allgemein zu erwarten ist, aber nicht, was genau kommt. Diese Angaben dürfen bewusst kryptisch sein.
- `[Idee]` Loadouts: Ausrüstung und Waffenmodule werden passend zum Ziel der Expedition zusammengestellt. Wer falsch ausgerüstet ist, hat es schwer.
- Zufall ist erlaubt und darf einen Run auch einmal unfair machen, aber nur als Ausnahme. Gute Vorbereitung und durchdachtes Vorgehen müssen den Zufall merklich beherrschbarer machen. Der Spieler soll immer spüren, dass seine Entscheidungen den Verlauf verändern. Nicht gewollt ist das Gefühl, dem Spiel ausgeliefert zu sein, weil ohnehin alles zufällig ist.

### Designregeln `[Geplant]`

- Keine zeitbegrenzten Buffs, die Hektik erzeugen (wie Schreine in Diablo oder Path of Exile).
- Zufall dient Entscheidungen im Run (Weg, Risiko, Beute), nicht dem Aufbau des Builds.
- Jeder echte Treffer soll spürbar sein. Nicht getroffen zu werden ist das zentrale Ziel im Kampf.
- Erkunden kostet keine eigene Ressource, sondern Risiko für Lebenspunkte und Module. Es bringt Möglichkeiten, keine Stärke.

## 6. Buildbau: Verkabelung

Die Verkabelung bestimmt, wie Ausrüstung und Build zusammengestellt werden, vor allem bei den Angriffen. Sie übernimmt das Prinzip von Path of Exile, aber in einem kleinen, überschaubaren Rahmen, der sich allein umsetzen lässt. Sie ist ein Teil des Spiels, nicht seine Kernmechanik; im Kern steht das Gameplay im Run.

### Platine, Module und Trigger `[Geplant]`

- Der Charakter hat Slots wie eine Platine. Module (Waffen, Effekte) kommen in die Slots und werden durch Verknüpfungen kombiniert. Feste Slots für Antrieb und Mobilitätsmodul kommen hinzu.
- Für sich allein tut jedes Modul genau eine Sache. Interessant wird es durch die Verkabelung: Ein Kabel ist ein Trigger, der bei einem Ereignis eine Wirkung auslöst, z. B. „Gegner durch Feuerball getötet → 5 Feuerbälle ab dessen Position“ oder „Treffer eingesteckt → Schockwelle um den Spieler“.
- Vorbild sind die Trigger- und Support-Systeme von Path of Exile, im Umfang aber deutlich reduziert. Thematisch umgesetzt als Kabel und Interrupts.
- Endlosschleifen aus Triggern sind erlaubt und gewollt, dürfen das Spiel aber nicht zum Absturz bringen.
- Waffen werden zwischen den Runs aus gefundener Ausrüstung zusammengestellt, nicht während eines Runs gefunden und hochgestuft.

### Beschränkung auf zwei Waffen `[Geplant]`

Der Spieler trägt genau zwei Waffen, und verkabelt wird an diesen beiden. Ein einzelner Hauptangriff reicht nicht, weil ein Aufbau dann entweder Flächenschaden oder Schaden gegen starke Einzelziele abdeckt, aber nicht beides. Zwei Hauptangriffe halten die Verkabelung überschaubar, anders als in Path of Exile, wo beliebig viele Fertigkeiten verknüpft werden.

### Begrenzung der Trigger `[Idee]`

Path of Exile verknüpft Angriffe und Verteidigung beliebig, sodass auch defensive Ereignisse Angriffe auslösen. Um das klein zu halten, gibt es wenige Trigger, und Waffen wirken weitgehend für sich. Offen ist, ob Waffen an defensive Ereignisse wie „Schaden erlitten“ gehängt werden dürfen. Dagegen spricht der Umfang, dafür, dass gerade daraus besondere Builds entstehen:

- Schild getroffen oder zerbrochen → Explosion um den Spieler.
- Letzter Schildpunkt verbraucht → Gegner in der Nähe nehmen für eine Zeit doppelten Schaden.

Komplex wird die Verkabelung vor allem durch Ketten, bei denen ein Trigger den nächsten auslöst, weniger durch die Art des auslösenden Ereignisses. Ein seltenes, klar umrissenes Ereignis wie ein zerbrochener Schild ist deshalb leichter zu beherrschen als ein häufiges.

### Bausteine einer Verknüpfung `[Idee]`

Eine Verknüpfung besteht aus drei Teilen:

- **Auslöser (wann?):** bei Treffer einer eigenen Waffe, bei Kill, bei erlittenem Schaden, im festen Takt, bei Ablauf eines Projektils, bei Tod eines Ziels mit einem bestimmten Effekt. Ein manueller Auslöser auf Tastendruck steht unter der offenen Frage zur Steuerung (Abschnitt 8).
- **Wirkung (was?):** Projektil, Welle, Aura, Mine oder statisches Feld, Statuseffekt.
- **Unterstützung (wie?):** verändert die Wirkung, z. B. mehr Projektile oder Wellen, Durchdringung von `n` Zielen, Weiterspringen zum nächsten Ziel, stärkerer Rückstoß, größerer Radius.

Beispiele:

- Projektil trifft → Explosion (Granate, siehe Teil III).
- Kill + Welle + Rückstoß: Jeder besiegte Gegner erzeugt eine Druckwelle, die heranstürmende Gegner wegschleudert.
- Schaden eingesteckt + Splittergeschoss: Verteidigungssalve in alle Richtungen, wenn der Schild bricht.
- Ziel stirbt mit Schaden über Zeit → der Effekt springt auf Gegner im Umkreis über.
- Angriff trifft Ziel mit mehreren Effekten → Detonation, Schaden pro Effekt.

### Werte und Modulschaden `[Geplant]`

- Werte wie Feuerrate, Schaden, Projektilanzahl oder Durchdringung sind Grundwerte, die über Modifikatoren aus Ausrüstung, Modulschaden und Meta-Progression verändert werden.
- Bei Treffern kann ein Modul beschädigt werden und arbeitet dann für den Rest des Runs schwächer.

## 7. Ausbaustufen

### Minimale erste Version `[Geplant]`

- 3 Kampfmaps hintereinander, jede endet bei voller Fortschrittsleiste, danach endet der Run
- 1 Ausrüstungsslot, 1 Modul mit 1 Trigger
- Inventar, das beim Tod verloren geht, dazu ein Lager
- 1 Gegnertyp (Bit) mit angekündigtem Angriff
- `[Idee]` Von den vier Wegen, Beute zu sichern (Boss, Nebenausgang, Tresor, sicherer Slot), in der ersten Version nur Boss und Tod bauen und prüfen, ob die Spannung schon ohne den Rest trägt. Vorschlag, nicht entschieden. Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.

### Später `[Idee]`

- Erkundbare Maps mit eigenem Levelgenerator und vorab platzierten Gegnern
- Kisten mit Minigame zum Öffnen (Vorbild: Stellar Blade)
- Crafting aus gefundenen Materialien (Verbrauchsgüter wie Heiltränke oder Teleport-Gegenstände, Basisversionen aus Fragmenten)
- Map-Modifikatoren (z. B. höhere Gegnerdichte gegen bessere Beute)
- Große Bosse als eigene Kämpfe, Bosse mit festen Beutetypen

## 8. Offene Fragen zum Konzept

- Woraus besteht die Meta-Progression außer Ausrüstung, Level, Karma und Hackergruppen?
- Werte beim Aufstieg: frei verteilbare Punkte wie in Diablo 2 (passt zur Planung, braucht aber ein Zurücksetzen für Fehlpunkte) oder feste Werte? Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.
- Wie hoch ist die Chance auf Modulschaden, und hängt sie von der Höhe des Treffers ab?
- Welche Antriebe passen zu welchen Mobilitätsmodulen?
- Wird das Level als Knotenkarte oder als Räume mit Türen und Minimap dargestellt?
- Steuerung: teilweise beantwortet. Die Waffen kämpfen automatisch, der Spieler steuert Bewegung und aktive Fähigkeiten wie Ausweichen, Hacken, Kontrolleffekte und Parieren (Abschnitt 23). Offen bleibt der Rest der ursprünglichen Frage: Bleibt der Kampf vollständig automatisch, während Dinge ohne Schaden (Hacken, Dash, andere Mobilität) aktiv ausgelöst werden? Oder gibt es auch gezielte Kampfskills? Ziel ist eine Steuerung ohne Maus, die auch mit Controller funktioniert. Kandidat für das Anvisieren: automatische Auswahl des nächsten passenden Ziels in einem Kegel in Blickrichtung, mit Taste zum Durchschalten. Klärt sich erst, wenn Hacken und aktive Fähigkeiten spielbar sind.

---

# Teil II – Gegner

## 9. Verhalten und Grundgegner

### Grundregel `[Geplant]`

Gegner verursachen standardmäßig keinen Kontaktschaden, sondern greifen mit angekündigten Angriffen an. Ein Angriff ist eine Schleife aus Zuständen mit Timer: verfolgen → aufladen (sichtbar) → auslösen → Abklingzeit → verfolgen. Gegner können den Spieler körperlich blockieren, ohne Schaden zu verursachen. Kontaktschaden ist eine Eigenschaft einzelner Gegnertypen, z. B. brennender Gegner, die man erkennbar nicht berühren darf. Standardgegner sind ohne Upgrades langsamer als der Spieler.

### Grundgegner

- `[Umgesetzt]` **Bit:** kleines Quadrat, Nahkämpfer. Läuft auf den Spieler zu, lädt sich in dessen Nähe sichtbar auf und sendet eine kleine Welle um sich aus. Wer in der Welle steht, wird getroffen. Danach folgt eine Abklingzeit, das Bit verfolgt den Spieler weiter und greift erneut an, bis es zerstört wird. Umgesetzt als Eintrag `"bit"` in `ENEMY_DEFINITIONS` mit KI `chaser` und Waffe `enemy_wave`.
- `[Umgesetzt]` **Byte:** Fünfeck, Fernkämpfer. Hält Abstand (KI `ranger`: bleibt knapp innerhalb der Reichweite seiner Waffe stehen) und schießt auf den Spieler. Seine Waffe `enemy_rifle` ist ein eigener Eintrag in `WEAPON_DEFINITIONS`: Sie lädt sichtbar auf, zieht dabei eine Ziellinie, die von Gelb nach Rot wechselt, und feuert eine Kugel, die nur kurz lenkt. Zurzeit sind das Drehrate 60 °/s für 0,5 s; die Werte sind vorläufig, das Balancing kommt später. Die Rifle des Spielers ist ein eigener Eintrag und davon unabhängig. Beim Tod zerbricht das Byte (Effekt beim Tod, siehe unten), und 1–3 Bits erscheinen an seiner Position. `[Idee]` Mit Modifikatoren bis zu 8 Bits.
    - Erster Schritt `[Umgesetzt]`: Die Bits erscheinen leicht versetzt (bis 20 px) und verfolgen sofort.
    - Später `[Idee]`: Die Bits werden in zufällige Richtungen weggeschleudert, wackeln kurz und verhalten sich danach wie normale Bits. Zustände: weggeschleudert → wackeln → verfolgen. Das ist ein Startzustand der KI.

### Weitere Verhaltensmuster `[Idee]`

- **Fernkämpfer:** halten Abstand zum Spieler, folgen nur, wenn die Distanz zu groß wird, und greifen aus der Ferne an. Zielverhalten: entweder direkt auf die aktuelle Position oder mit Vorhalten auf die voraussichtliche Position.
- **Zusammenstellungen:** Gegner haben Rollen und wirken zusammen, z. B. Blocker und Ablenker zusammen mit einem Virus, oder Angriffe von zwei Seiten gleichzeitig.
- **Konter:** Gegnertypen, die gegen Nahkampf bzw. Fernkampf stark sind (siehe Abschnitt 5).

### Effekte beim Tod `[Umgesetzt]`

- Jeder Gegner kann beim Tod etwas auslösen. Das ist eine allgemeine Eigenschaft aller Gegner, keine Sonderregel einzelner Typen.
- Im Gegnereintrag steht `on_death`: eine Liste von Effekten, jeder mit seinem Namen in `"effect"` und seinen Werten. Ein Gegner ohne Effekte hat eine leere Liste (Standardwert).
- Code gibt es nur pro Effektart: je eine Funktion `(owner, values)` in `systems/effects.py`, `EFFECTS` ordnet den Namen der Funktion zu.
- Ausgeführt wird die Liste in `Enemy.die()`, bevor der Gegner verschwindet.
- Effektarten:
    - **Zerbröseln** (`crumble`) `[Umgesetzt]`: die Todesanimation, siehe Abschnitt 12. Der Effekt nennt nur eine Voreinstellung aus `ANIMATION_DEFINITIONS`.
    - **Gegner erzeugen** (`spawn`) `[Umgesetzt]`: Gegnerart, Anzahl als Bereich (zufällig) und Streuung. Erster Fall: Das Byte erzeugt 1–3 Bits.
    - **Waffe einmal feuern** `[Idee]`: löst beim Tod einmal eine Waffe aus `WEAPON_DEFINITIONS` aus. Damit sind Minen um den toten Gegner (abgelegte Projektile), eine Explosion (Welle) oder Projektile in alle Richtungen abgedeckt, ohne eigenen Effekt für jeden Fall.
- Abgrenzung zum Event Bus: `on_death` ist das eigene Verhalten eines Gegners und gehört direkt in `die()`. Trigger aus der Verkabelung des Spielers, etwa „Gegner getötet → 5 Feuerbälle“, laufen später über den Event Bus, weil der Gegner davon nichts wissen soll.
- Begriffe: „Effekt“ steht für Effekte beim Tod und für Statuseffekte. Die Todesanimation ist der Effekt `crumble`, der ein Objekt `Animation` erzeugt.

## 10. Gegnerideen `[Idee]`

### Thema: kaputte Daten

Optik angelehnt an das Hacking-Minispiel aus NieR:Automata. Gegner stellen abstrakt technische Bausteine dar: kaputte Bits, Dateifragmente, fehlerhafte Berechnungen, Schadsoftware. Der Begriff liefert jeweils das Verhalten mit.

**Standard und Schwärme**

- **Kaputtes Bit:** Rechteck mit 0 oder 1, eine Ecke abgebrochen oder angerissen. Optik-Idee für den Standardgegner Bit.
- **Byte:** größer, zerfällt beim Tod in mehrere Bits (siehe Grundgegner).
- **Spam:** viele, schnell, kaum Lebenspunkte. Schwarmgegner.
- **Bug:** läuft im Zickzack statt direkt auf den Spieler zu, schwer zu treffen.

**Besondere Mechaniken**

- **Virus:** greift den Spieler nicht direkt an, sondern wandert über die Map und sucht andere Gegner.
    - Hat er ein Ziel gewählt, zeigt ein Leuchteffekt, welchen Gegner er anpeilt. Danach wird er schneller.
    - Erreicht er das Ziel, infiziert er es: Der Gegner wird zur Virusvariante mit leicht erhöhten Werten (Lebenspunkte, Geschwindigkeit usw.).
    - Stirbt ein infizierter Gegner, platzt eine Virusblase und setzt neue Viren frei, die Gegner in der Nähe infizieren können.
- **Wurm:** Kette aus Segmenten, die dem Kopf folgen. Jedes Segment hat eigene Lebenspunkte.
- **Speicherleck:** hinterlässt eine wachsende Fläche, die Schaden macht oder verlangsamt.
- **Glitch:** teleportiert sich kurze Strecken und flackert.
- **Trojaner:** sieht aus wie ein Beute-Gegenstand und greift an, wenn der Spieler ihn einsammeln will.
- **Deadlock:** zwei verbundene Gegner. Stirbt nur einer, belebt der andere ihn wieder; beide müssen kurz nacheinander sterben.
- **Endlosschleife:** kreist um einen festen Punkt statt den Spieler zu verfolgen und versperrt Wege.

**Fernkämpfer und Stationäre**

- **Ping:** hält Abstand und schießt Pakete.
- **Firewall:** stationär. Wand oder Geschütz, das einen Bereich abriegelt.

**Bosse**

- **Stack Overflow:** stapelt sich zu einem Turm, der immer höher wird; oben fallen Teile ab.
- **Rootkit:** taucht in den Boden ab, ist dann unverwundbar und taucht an anderer Stelle wieder auf.

### Gegner über ihre Angriffe

Diese Gegner ergeben sich aus Angriffsideen. Die Zerlegung in Waffe und KI steht in Abschnitt 18.

- **Selbstzerstörer:** läuft auf den Spieler zu, lädt bei Kontakt auf und explodiert.
- **Netzträger:** zwei Gegner spannen zwischen sich eine Schnur wie einen Laser und fahren um den Spieler herum, damit er hineingerät. Wer die Schnur berührt, bekommt Schaden.
- **Klammerer:** springt den Spieler an, hängt an ihm und verlangsamt ihn oder verursacht Schaden, solange er festhängt.
- **Laserschütze:** erfasst den Spieler, lädt sichtbar auf und feuert einen Strahl.

### Weitere Ideen

- **Stationäre Gegner:** Geschütze, die an einer Stelle spawnen, nicht laufen können und aus der Ferne angreifen.
- **Unregelmäßige Form:** Gegner als Brocken mit Dellen statt als saubere Kreise. Nur die Darstellung ändert sich, die Hitbox bleibt ein Kreis.
- **Weit entfernte Gegner:** offen, ob Gegner verschwinden oder versetzt werden, wenn der Spieler sich weit von ihnen entfernt. Alle Gegner töten zu müssen, wäre die strengere Variante.
- **Getarnte Gegner:** setzen sich unauffällig in die Wandstruktur des jeweiligen Levelthemas und springen den Spieler an, wenn er in die Nähe kommt.
- **Mimik:** Truhe, die sich beim Öffnen als Gegner entpuppt.
- **Sicherheitssysteme:** Kameras und Geschütze mit Sichtkegel. Kameras drehen sich hin und her und alarmieren Gegner in der Nähe, Geschütze schießen nach einem Warnton. Zerstören, umfahren oder hacken und übernehmen.

## 11. Spawning und Wellen

Im Spielkonzept ist jeder Kampf ein Raum im Level. Ein Kampfraum ist geschafft, wenn die Fortschrittsleiste über eine festgelegte Zahl an Kills voll ist. Die folgenden Mechanismen steuern, welche Gegner innerhalb einer Map auftauchen.

`[Umgesetzt]` `Spawner` erzeugt alle `spawn_interval` Sekunden einen Gegner. Der Typ wird zufällig aus `spawn_enemies` des Map-Eintrags gewählt, die Position liegt im Abstand `spawn_distance` vom Spieler in zufälliger Richtung. Richtungen, die außerhalb der Map enden, werden verworfen, nach 20 Fehlversuchen fällt der Spawn aus.

`[Idee]` Der Spawner hält eine Tabelle mit Startzeit, Gegnertyp und Gewicht. Aus allen Einträgen, deren Startzeit erreicht ist, wird gewichtet zufällig gewählt.

```python
# (ab Sekunde, Gegnertyp, Gewicht)
SPAWN_TABLE = [
    (0, "bit", 5),
    (30, "byte", 2),
]
```

- Standardgegner spawnen im Umkreis um den Spieler, immer außerhalb des sichtbaren Bereichs. Das Auftauchen eines Gegners soll nie zu sehen sein. Einzelne Gegner wie Bosse können dagegen an festen Stellen der Map stehen.
- Spawnrate und Gegnerstärke steigen mit der Spielzeit.
- Feste Wellen zu bestimmten Zeitpunkten, mit Ankündigung.
- Wellen, die durch Ereignisse ausgelöst werden: Item aufsammeln, bestimmten Bereich betreten.

## 12. Schaden und Treffer

- `[Umgesetzt]` Jede Waffe verursacht Schaden über `take_damage(amount, source)`.
- `[Umgesetzt]` Seit 10.12.2026 ist `take_damage(target, amount, source)` eine Funktion in `systems/combat.py`, die für jedes Objekt gilt; Lebenspunkte fallen nie unter 0 (Abschnitt 27, „Objekte, Systeme und Kampfregeln“).
- `[Umgesetzt]` Trefferblitz: Getroffene Gegner tauschen für einen Moment die Farben von Rand und Kern. Damit das sichtbar ist, ist bei allem, was getroffen werden kann, der Rand deutlich heller als der Kern. Die Modi `"invert"` und `"fixed"` bleiben in `config.py` wählbar.
- `[Verworfen]` Getroffene Gegner kurz weiß überzeichnen, mit 80 % Deckkraft. _Ersetzt durch den Farbtausch._
- `[Umgesetzt]` Todesanimation: Gegner zerbröseln in kleine Brocken in Kern- und Randfarbe, die in Grüppchen auseinanderfliegen, abbremsen, nach oben wegtreiben, durchsichtig werden und verschwinden. Umsetzung als Effekt `crumble` mit einem Objekt `Animation` ohne Hitbox; die Werte stehen als Voreinstellung in `data/animation_data.py`, damit derselbe Stil für viele Gegner gilt.
- `[Umgesetzt]` Einschlag: Bei einem Treffer fliegen Splitter zurück und bewegen sich mit dem Ziel mit; tötet der Treffer, fliegen sie nach vorn durch.
- `[Idee]` Lebensbalken über Gegnern: erscheint erst nach dem ersten Schaden, schlichter Balken ohne Zahlen, Höhe und Abstand zum Gegner wie die Randstärke. Gelb, unter 30 % rot als Anzeige für eine spätere Execute-Mechanik. Entfällt, falls es den Bildschirm zu unruhig macht. Geborgen, siehe Teil VII, B-06.
- `[Geplant]` Schadensmodell: Gegner zeigen ihren Zustand in Stufen (z. B. voll, ab 1/3 Schaden erste Risse, ab 2/3 abgebrochene Ecken und bröckelige Kanten), mit einem vorgerenderten Bild pro Typ und Stufe. Gegner können auch angeschlagen spawnen, mit weniger als vollen Lebenspunkten.
- `[Geplant]` Einschlagwinkel: Splitter fliegen um die an der getroffenen Kante gespiegelte Flugrichtung (Normale aus `collide()`). Ein flacher Treffer gleitet nach hinten weg, ein senkrechter prallt zurück und streut zu beiden Seiten. Haken: Schnelle Kugeln stecken beim Erkennen schon im Gegner, die kürzeste Schiebung zeigt dann manchmal durch die falsche Kante. Die Kante wird deshalb über die Position im vorigen Frame bestimmt.
- `[Umgesetzt]` Bei der Trefferprüfung bricht die Schleife über die Ziele eines Projektils ab, sobald das Projektil verschwunden ist. Jedes Projektil trifft jedes Ziel höchstens einmal.
- `[Geplant]` Getötete Gegner zählen zur Fortschrittsleiste der Map und können Beute fallen lassen (Gegenstände, Tresor-Marken, Währung).

---

# Teil III – Waffen

## 13. Grundprinzip `[Umgesetzt]`

Waffen feuern automatisch. Im Setting sind sie selbst programmierte, eigenständige Waffensysteme, die sich im Einsatz allein um den Kampf kümmern. Der Spieler steuert die Bewegung und löst aktive Fähigkeiten aus: ausweichen, hacken, Kontrolleffekte, parieren. Diese Fähigkeiten sind keine Waffen.

`[Geplant]` Der Spieler trägt genau zwei Waffen. Eine ist zu wenig, zwei sind fair. Es gibt keine festen Rollen: Zwei Flächenwaffen, zwei Waffen gegen Einzelziele oder eine Mischung sind gleichermaßen erlaubt.

`[Idee]` Jeder Gegnerangriff ist eine Waffe, die früher oder später auch der Spieler tragen kann. Der Spieler ist stärker als die Gegner, weil er seine Waffen über Trigger und Verbesserungen ausbaut. Ob das trägt, wird ausprobiert.

`[Geplant]` **Waffenschalter** (10.12.2026): Der Spieler kann seine Waffensysteme ein- und ausschalten. Heute sind sie dauerhaft an. Die Steuerung des Spielers bleibt bei Bewegung und Interaktion (Markieren zum Hacken, Kontrolleffekte), den Schaden verwalten die Waffen selbst, solange sie eingeschaltet sind. Aus dem Gespräch vom 10.12.2026.

`[Umgesetzt]` Waffenschalter (10.12.2026): Taste E schaltet alle Waffen des Spielers gemeinsam ein und aus (`Player.switch_weapons()`, Meldung `weapons_switched`). Jede Waffe hat das Attribut `active`; ist es aus, beginnt sie keinen neuen Zyklus (keine Zielwahl, kein Aufladen). Ein Aufladen, das beim Ausschalten schon läuft, wird noch abgefeuert. Geprüft wird beim Beginn eines Zyklus in `update()`, nicht in `fire()`: sonst würde eine ausgeschaltete Waffe weiter Ziele wählen und sichtbar aufladen.

Aufbau in drei Ebenen:

1. **Basisklasse `Weapon`:** Intervall, Timer, Schaden, Reichweite, Projektilanzahl. Der Besitzer hält eine Liste von Waffen und ruft bei jeder jeden Frame dieselbe Methode auf, ohne den konkreten Typ zu kennen.
2. **Mechaniktypen:** legen fest, _wie_ eine Waffe wirkt.
3. **Varianten:** Einträge in `WEAPON_DEFINITIONS`, die Werte und Aussehen ändern.

Waffe und Projektil sind getrennt: Die Waffe entscheidet, wann und auf wen gefeuert wird; das Projektil bewegt sich und trifft. Wie das heute im Code umgesetzt ist, steht in `docs/architecture.md`.

## 14. Bausteine eines Angriffs `[Idee]`

Die meisten Angriffsideen sind keine einzelne Waffe, sondern eine Kombination aus mehreren Bausteinen. Bevor eine Idee umgesetzt wird, wird sie in diese Bausteine zerlegt. So zeigt sich, welcher Teil schon existiert und welcher neu gebaut werden muss.

|Baustein|Frage|Ort im Code|
|---|---|---|
|Waffe|Wann wird ausgelöst, wie lange aufgeladen, auf welche Ziele?|`objects/weapon.py`, vorhanden|
|Zielregel|Welche Ziele werden ausgewählt?|heute fest in `select_targets()`|
|Projektil|Wie bewegt sich der Angriff, und was passiert beim Treffer?|`objects/projectile.py`, vorhanden|
|Form|Welche Hitbox hat das Projektil?|`systems/shapes.py`, Strecke und Kreissektor fehlen|
|Statuseffekt|Was bleibt nach dem Treffer am Ziel hängen?|fehlt|
|KI|Wie bewegt sich ein Gegner, damit seine Waffe wirken kann?|`systems/ai.py`: `chaser`, `ranger`, `idle`|
|Bewegungsangriff|Übernimmt der Angriff kurz die Bewegung des Besitzers?|fehlt|
|Trigger|Welches Ereignis löst welche zusätzliche Wirkung aus?|fehlt|

Beispiel Granate: Die Waffe wählt ein Ziel, das Projektil fliegt gerade und erzeugt beim ersten Kontakt eine Explosion, die Explosion ist ein zweites Projektil mit Fläche. Damit ist die Granate zugleich der erste Fall von „Projektil erzeugt Projektil“, also der kleinste mögliche Trigger.

## 15. Mechaniktypen `[Idee]`

Umgesetzt sind „Zielsuchend“ (Rifle) und „Welle“ (Bit), alle anderen Typen sind Ideen.

`[Idee]` Ablauf des Laserstrahls: erst eine dünne Ziellinie als Vorwarnung, dann feuert der Strahl schlagartig, wird kurz sehr breit und verschwindet. Hitbox als Kapsel (Strecke + Radius), die Breite folgt der Animation. Geborgen, siehe Teil VII, B-07.

Ein Mechaniktyp beschreibt das Verhalten der Waffe, nicht das Aussehen des Projektils. Mehrere Typen unterscheiden sich nur in Zielregel und Flugbahn. „Zielsuchend“ und „Richtung“ teilen sich dieselbe Waffe; das eine Projektil verfolgt sein Ziel, das andere fliegt gerade in eine Richtung.

|Typ|Verhalten|Zerlegung|
|---|---|---|
|Zielsuchend|Feuert im Intervall auf die nächsten Gegner, ein Projektil pro Ziel. Das Projektil lenkt im Flug mit begrenzter Drehrate zu seinem Ziel. Heute die Rifle.|Zielregel „nächster“, Projektil `Bullet`|
|Richtung|Feuert in die zuletzt gelaufene Richtung, das Projektil verfolgt nicht.|Zielregel „Blickrichtung“ (Punkt statt Ziel), Projektil gerade|
|Orbit|Projektile kreisen um den Besitzer, optional mit schwankendem Radius (Oszillation) oder in Mustern statt im reinen Kreis.|dauerhaftes Projektil, Bahn relativ zum Besitzer|
|Spirale|Projektil kreist um den Besitzer und entfernt sich dabei immer weiter, die Spirale wird größer (Vorbild: Hammerdin aus Diablo 2).|Bahn relativ zum Startpunkt, Radius wächst mit dem Alter|
|Aura|Bereich um den Besitzer, der regelmäßig Schaden verursacht oder Effekte auslöst.|Projektil mit Fläche, folgt dem Besitzer, trifft im Takt erneut|
|Kettenblitz|Springt von Gegner zu Gegner. Direktschaden und Schaden über Zeit sind in derselben Waffe kombinierbar.|Sofort-Treffer, sucht nach jedem Treffer das nächste Ziel|
|Zufallsziel|Trifft einen zufälligen Gegner auf dem Bildschirm sofort, wie ein Blitzeinschlag.|Zielregel „zufällig“, Sofort-Treffer (Hitscan)|
|Laser|Erfasst ein Ziel, lädt sichtbar auf und feuert dann einen Strahl, der Gegner auf der ganzen Linie trifft.|`charge_time` mit Zielerfassung, Sofort-Treffer entlang einer Strecke, Durchdringung|
|Granate|Fliegt und explodiert bei der ersten Kollision mit Gegner, Wand oder zerstörbarem Objekt.|gerades Projektil, erzeugt beim Treffer eine Explosion|
|Splittergeschoss|Zerspringt bei Wand- oder Gegnerkontakt oder nach Ablauf seiner Lebensdauer in einen Fächer aus kleineren Projektilen.|gerades Projektil, erzeugt beim Treffer oder am Ende mehrere Projektile|
|Boomerang|Fliegt durch Gegner hindurch, trifft dabei und kehrt zurück, entweder auf derselben Geraden oder hin gerade und zurück im Bogen.|Projektil mit Hin- und Rückweg, durchdringt alles|
|Stoß|Kurzer gerader Stich in Richtung des Ziels, etwa ein Speer. Optische Abwechslung zur Welle.|kurzlebiges Projektil, Strecke vom Besitzer zum Ziel|
|Schwung|Schlag in einem Bogen vor dem Besitzer.|kurzlebiges Projektil mit Kreissektor als Form|
|Welle|Ring oder Kreisfläche, die um den Besitzer wächst. Nahkampf ohne Schlagrichtung, heute der Angriff des Bits.|Projektil `Wave`|
|Fallen|Hinterlässt beim Laufen oder Stehen Objekte mit Hitbox, die bei Kontakt mit Gegnern wirken.|abgelegtes Projektil mit langer Lebensdauer|
|Geschütz|Legt ein Objekt ab, das selbst Ziele sucht und auf sie feuert (Vorbild: Fallen der Assassine aus Diablo 2).|abgelegtes Objekt mit eigener Waffe, siehe Minions|
|Selbstzerstörung|Der Besitzer explodiert und verursacht Schaden im Umkreis. Für Gegner, die sich opfern.|kurze Reichweite, Aufladen, Explosion, Besitzer stirbt beim Feuern|

## 16. Projektile `[Idee]`

Umgesetzt ist, was in der Spalte „Heute“ steht.

Ein Projektil hat zwei Eigenschaften, die sich frei kombinieren lassen: seine Bahn und sein Verhalten beim Treffer.

`[Verworfen]` Die Bahn als austauschbares Verhalten (`projectile_movement`) mit den ersten beiden Bahnen „verfolgend“ und „gerade“, geplant am 06.12.2026. _Ersetzt durch die Drehrate: Gerade und verfolgend sind zwei Werte desselben Verhaltens._ `projectile_movement` bleibt als Idee für Bahnen, die sich nicht über die Drehrate ausdrücken lassen (siehe unten). Aus dem Gespräch vom 06.12.2026, siehe Teil VII, C.

`[Umgesetzt]` Fliegende Projektile (`Bullet`) haben eine **Drehrate** (`projectile_turn_rate`, Grad pro Sekunde). Das Projektil hat eine eigene Flugrichtung, startet in Richtung des Ziels und darf sich pro Frame höchstens um Drehrate × `dt` zum Ziel drehen. Drehrate 0 fliegt gerade, ein sehr hoher Wert verfolgt perfekt, dazwischen fliegt es wie eine Rakete mit Wendekreis, der man ausweichen kann. Gerade und verfolgend sind damit keine zwei Bahnen, sondern zwei Werte desselben Verhaltens. Ob man ausweichen kann, hängt von Drehrate und Geschwindigkeit im Verhältnis zum Spieler ab; ein Projektil mit hoher Drehrate muss man parieren. Stirbt das Ziel, fliegt das Projektil in seiner letzten Richtung weiter. Die Richtung ist ein eigener Richtungsvektor `direction`; die Geschwindigkeit kommt getrennt aus `projectile_speed`. Das Projektil verschwindet bei Kollision (`on_hit()`) oder am Ende seiner Lebensdauer, nicht mehr am Zielpunkt. Bei mittlerer Drehrate kann es dauerhaft um sein Ziel kreisen, weil der Wendekreis zu groß ist; das ist gewollt, denn wer wieder losläuft, wird möglicherweise doch noch getroffen. Zusätzlich begrenzt `projectile_homing_time` die Lenkung zeitlich: Danach fliegt das Projektil gerade weiter (`None` lenkt bis zum Ende).

`[Verworfen]` Die Lenkung nach einer festen Zahl von Nachjustierungen beenden (06.12.2026). `update()` justiert in jedem Frame nach, dieselbe Zahl wäre bei 60 FPS eine halbe Sekunde, bei 144 FPS nur gut 0,2 s. _Ersetzt durch die Lenkzeit in Sekunden (`projectile_homing_time`), gemessen am Alter der Kugel._

`[Geplant]` Weitere Lenkgrenzen als zusätzliche Bedingungen für das Ende der Lenkung, sobald ein Gegner sie braucht: ein Drehbudget in Grad (`projectile_turn_limit`) und das Aufhören, sobald das Ziel hinter dem Projektil liegt (Winkel über 90°).

`[Idee]` Bahnen, die sich nicht über die Drehrate ausdrücken lassen (Orbit, Spirale, Bumerang, am Besitzer), werden später ein austauschbares Verhalten wie die KI eines Gegners: ein Eintrag `projectile_movement` und je eine kleine Klasse pro Bahn. Die Bahn hängt nicht an der Art des Projektils; auch ein länger aktiver Strahl kann eine Drehrate haben und dem Ziel nachfräsen.

`[Geplant]` Parrybox: Parierbare Projektile haben eine zweite, unsichtbare und größere Form. Solange das Parierfenster offen ist, wird sie gegen die Hitbox des Spielers geprüft; überschneiden sie sich, gelingt die Parade.

`[Umgesetzt]` Jedes Projektil hat eine Lebensdauer und verschwindet danach. `Bullet` löst sich in den letzten `projectile_dissolve_time` Sekunden auf: Es ist dann harmlos, schrumpft und verliert nach und nach Stücke. Eine maximale Strecke ist nicht nötig, weil sie sich bei fester Geschwindigkeit aus der Lebensdauer ergibt. Für verfolgende Projektile ist die Lebensdauer die Gegenwehr: Wer lange genug ausweicht, entkommt ihnen. Weitere Gegenmittel sind eine unterbrochene Sichtlinie, später durch Wände, und das Parieren.

### Bahnen

|Bahn|Beschreibung|Heute|
|---|---|---|
|fliegend mit Drehrate|eigene Flugrichtung, dreht sich höchstens um die Drehrate zum Ziel; 0 = gerade, hoch = verfolgend, dazwischen Rakete. Fliegt bis zum Ende seiner Lebensdauer und verschwindet nicht an der Stelle, an der das Ziel stand|`Bullet` (`projectile_turn_rate`, `projectile_homing_time`)|
|wachsend am Besitzer|wächst an der Position des Besitzers auf volle Größe|`Wave`|
|um den Besitzer|Kreis, schwankender Kreis oder Spirale|fehlt|
|hin und zurück|gerade hin, gerade oder im Bogen zurück zum Besitzer|fehlt|
|sofort|kein Flug, trifft im selben Frame und bleibt kurz als Effekt sichtbar|fehlt|
|zwischen zwei Besitzern|Strecke zwischen zwei Objekten, existiert, solange beide leben|fehlt|
|abgelegt|bleibt an der Stelle liegen, an der es erzeugt wurde|fehlt|

### Verhalten beim Treffer

- verschwindet beim ersten Treffer (heute `Bullet`)
- durchdringt `n` Ziele und verschwindet danach. Mit `n` als Grundwert kann ein Modifikator die Durchdringung erhöhen, etwa ein stärker werdender Laser.
- durchdringt alles und endet erst mit seiner Lebensdauer (heute `Wave`)
- erzeugt beim Treffer oder am Ende ein weiteres Projektil (Granate → Explosion, Splittergeschoss → Fächer)
- trifft im Takt erneut dasselbe Ziel (Aura). Dafür muss `hit_targets` nach einer Wartezeit wieder freigegeben werden; heute trifft jedes Projektil jedes Ziel nur einmal.
- stößt das Ziel zurück. Bei der Welle sind dafür Startradius, Wachstumsgeschwindigkeit, Endradius und Rückstoßstärke als Werte denkbar.

### Fehlende Formen

`shapes.py` kennt Kreis, Rechteck, Dreieck, Fünfeck und Sechseck. Für Laser, Speer und die Schnur zwischen zwei Gegnern wird eine Strecke mit Dicke gebraucht (Kapsel), für den Schwung ein Kreissektor. Beide müssen sich mit jeder anderen Form schneiden lassen wie die bestehenden Formen.

### Optik `[Umgesetzt]`

Projektile haben keine eigenen Farben. Jede Waffe nennt einen Stil (`projectile_style`): warm für Gegner, kühl für den Spieler, mit Verlauf, Glanzpunkt und weichem Schatten. Siehe Abschnitt 25.

`[Verworfen]` Füllung und Rand pro Waffe (`projectile_border_color` im Eintrag der Waffe). _Ersetzt durch die Projektilstile._

## 17. Bewegungsangriffe `[Idee]`

Bei diesen Angriffen übernimmt die Waffe für kurze Zeit die Bewegung ihres Besitzers. Das widerspricht dem Grundprinzip, dass der Spieler nur die Bewegung steuert, und muss vor der Umsetzung entschieden werden.

- **Dash mit Schwung:** Der Besitzer springt ein Stück in Laufrichtung vor und schlägt danach einen Schwung vor sich.
- **Kugel:** Der Besitzer wird zur Kugel (Schild um ihn gezeichnet oder eigene Animation), rollt durch die Gegend, prallt mehrmals ab und schadet allem, was er trifft (Vorbild: Hogger aus Heroes of the Storm).
- **Katapult:** Der Besitzer heftet sich kurz an den nächsten Gegner, schleudert sich von dort zum nächsten Gegner und prallt von diesem in eine Richtung ab. Liegt zwischen Angriff und Bewegungsfähigkeit.
- **Anspringen und Festklammern:** Ein Gegner springt den Spieler an und hängt an ihm. Solange er festhängt, verlangsamt er den Spieler oder verursacht Schaden. Siehe Abschnitt 18.

Für die KI gibt es dafür schon das Muster `is_rooting()`: Die Waffe meldet ihren Zustand, die KI richtet ihre Bewegung danach. Ein Bewegungsangriff wäre die stärkere Form davon, bei der die Waffe die Bewegung nicht nur blockiert, sondern selbst vorgibt.

## 18. Gegnerwaffen und KI `[Idee]`

Umgesetzt sind Bit und Byte, alle anderen Zeilen sind Ideen.

Viele Gegnerangriffe funktionieren nur zusammen mit einem passenden Verhalten. Der Waffenteil kommt in `WEAPON_DEFINITIONS`, der Verhaltensteil als Klasse in `ai.py`.

|Gegner|Waffe und Projektil|KI|
|---|---|---|
|Bit|Welle (`enemy_wave`)|verfolgt den Spieler, bleibt beim Aufladen stehen (`chaser`)|
|Byte|`enemy_rifle`: Aufladezeit mit Ziellinie und eine Kugel, die nur kurz lenkt, damit der Angriff angekündigt und ausweichbar ist|hält Abstand zum Spieler, bleibt beim Aufladen stehen (`ranger`)|
|Selbstzerstörer|Selbstzerstörung: Aufladen bei Kontakt, Explosion, Besitzer stirbt|verfolgt den Spieler|
|Netzträger|Strecke zwischen zwei Gegnern, die bei Berührung Schaden macht, wie ein gespanntes Netz|zwei Gegner als Paar, die um den Spieler herumfahren, damit die Schnur ihn kreuzt|
|Klammerer|Bewegungsangriff: anspringen und festhalten, dazu ein Statuseffekt auf dem Spieler|verfolgt, springt aus kurzer Entfernung, folgt danach der Position des Spielers|
|Laserschütze|Laser mit sichtbarer Zielerfassung und Aufladen|bleibt beim Aufladen stehen (`stand_while_charging`)|

Der Netzträger braucht als einziger eine KI, die zwei Gegner gemeinsam steuert. Das ist ein neuer Fall, weil jede KI heute nur ihren eigenen Besitzer kennt.

`[Geplant]` **Die KI ist das ganze Verhalten eines Gegners** (10.12.2026): nicht nur die Bewegung, sondern auch, ob, wann und wen er angreift, ob er sich versteckt und wie er mit anderen Gegnern zusammenwirkt. Ein Gegner muss aufhören können anzugreifen, sonst lassen sich keine interessanten Verhaltensmuster bauen. Heute feuern die Waffen der Gegner selbst, sobald ein Ziel in Reichweite ist, wie die des Spielers. Für den Spieler bleibt es dabei, dass die Waffen selbstständig arbeiten (Abschnitt 13). Die Regel „KI entscheidet nur die Bewegung, die Waffen feuern selbst“ in `docs/architecture.md` unterschied nicht zwischen Spieler und Gegner und ist dort am 10.12.2026 korrigiert. Aus dem Gespräch vom 10.12.2026.

## 19. Zielauswahl

`[Umgesetzt]` für die Regel „nächster Gegner“, `[Idee]` für alle weiteren Regeln.

Die Standardwaffe zielt auf die nächsten Gegner. Dafür werden die Gegner in Reichweite nach Abstand sortiert und die ersten `n` anvisiert, `n` ist die Projektilanzahl der Waffe. Ein zusätzliches Projektil trifft so das nächste weitere Ziel statt zweimal dasselbe. Gibt es weniger Ziele als Projektile, liefert der Slice einfach alle vorhandenen. Die Auswahl des Ziels ist eine eigene Regel, damit Waffen und Minions sie austauschen können.

Ideen für weitere Regeln:

- nächster Gegner (Standard)
- zufälliger Gegner auf dem Bildschirm (Zufallsziel)
- Blickrichtung des Besitzers, liefert einen Punkt statt eines Gegners (Richtung)
- Gegner mit den meisten Lebenspunkten
- schnellster Gegner
- Gegner mit den wenigsten Lebenspunkten
- bereits verletzter Gegner, davon der mit den wenigsten Lebenspunkten
- Fernkämpfer zuerst
- Bosse zuerst
- stationäre Ziele zuerst (z. B. Geschütze, die nicht laufen können)

`[Geplant]` Vorhalten: Die Waffe zielt beim Abschuss dorthin, wo das Ziel sein wird. Nutzt `GameObject.velocity`, gedacht für Bosse und besondere Gegner.

Eine Waffe kann eine Regel fest mitbringen, etwa eine Waffe, die Fernkämpfer priorisiert. Die Regel „Blickrichtung“ zeigt, dass eine Regel nicht immer ein Objekt liefert. Projektile, die heute ein `target` erwarten, müssen dann auch mit einem Zielpunkt arbeiten können.

## 20. Statuseffekte `[Idee]`

Effekte sind ein eigenes System, das jede Waffe nutzen kann. Ein Effekt hängt am getroffenen Objekt und wird jeden Frame mit `dt` aktualisiert, bis er abläuft.

### Kontrolleffekte

|Effekt|Bewegen|Handeln (Waffen)|Besonderheit|
|---|---|---|---|
|Slow|langsamer|ja|Geschwindigkeit mal Faktor|
|Root|nein|ja||
|Stun|nein|nein||
|Freeze|nein|nein|wie Stun, nach dem Ende folgt ein Slow|
|Ziehen|erzwungen|ja|Ziel wird zu einem Punkt gezogen (Death Grip), mehrere Ziele werden auf einen Haufen zusammengezogen|
|Rückstoß|erzwungen|ja|Ziel wird vom Angreifer weggestoßen|
|Verwirrung|ja|ja|Ziel bekommt `"enemy"` zusätzlich in seine `target_tags` und greift andere Gegner an|

Jeder Kontrolleffekt außer der Verwirrung lässt sich aus drei Angaben bauen: Darf das Ziel sich bewegen, darf es handeln, und mit welchem Faktor ändert sich seine Geschwindigkeit. Freeze ist dann kein eigener Mechanismus, sondern ein Stun, der beim Ablaufen einen Slow anlegt.

Damit Effekte wirken, darf die KI die Position nicht mehr ungefragt ändern. Heute prüft `Chaser` nur `is_rooting()` der eigenen Waffen. Mit Statuseffekten wird daraus eine allgemeine Abfrage am Besitzer, ob und wie schnell er sich bewegen und ob er handeln darf, die Waffen und Effekte gemeinsam beantworten. Erzwungene Bewegung (Ziehen, Rückstoß) läuft an der KI vorbei.

### Schadenseffekte

- **Schaden über Zeit (DoT):** verursacht im Takt Schaden, bis er abläuft.
- **Bleed:** Jeder Treffer füllt einen Aufbauwert, der langsam wieder sinkt. Erreicht der Wert eine Schwelle, verliert das Ziel auf einen Schlag viele Lebenspunkte, danach beginnt der Aufbau von vorn (Vorbild: Blutung in Dark Souls).
- **Ansteckung:** Stirbt ein Ziel mit DoT, springt der DoT auf Gegner im Umkreis über. So kann sich ein einzelner Treffer über die ganze Karte ausbreiten (Vorbild: Heuschrecken des Witch Doctor in Diablo 3).
- **Detonation:** Ein Angriff verursacht umso mehr Schaden, je mehr DoTs auf dem Ziel liegen, und kann sie dabei zum Platzen bringen (Vorbild: Hexenmeister in WoW).

Ansteckung und Detonation sind Trigger auf Effekten (Tod des Ziels, Treffer eines bestimmten Angriffs) und gehören damit zur Verkabelung.

## 21. Minions `[Idee]`

Minions sind Waffen mit eigener Bewegung.

- **Begleiter:** bleibt in einem Radius um den Spieler und läuft hinterher, sobald der Spieler den Radius verlässt. Ohne Gegner bewegt er sich leicht eigenständig. Sind Gegner in Sichtweite, läuft er hin und greift im Nahkampf an oder feuert auf sie.
- **Unterstützer:** bleibt direkt beim Spieler und greift dasselbe Ziel an wie der Spieler oder eine bestimmte Waffe.
- **Geschütz:** stationärer Minion. Ein Objekt ohne KI-Bewegung mit eigener Waffe. Weil `Weapon` vom Besitzer nur `position` und `target_tags` braucht, kann es dieselbe Klasse nutzen.

### Ideen: steuerbarer Begleiter

- Ein eigener Begleiter, der immer dabei ist, etwa bei einer Jägerklasse (mehrere Charaktere sind vorerst ausgeklammert).
- Modi, umschaltbar per Hotkey:
    - **Bewachen:** bleibt beim Spieler und greift das nächste Ziel an.
    - **Streifen:** bewegt sich frei über die Karte.
- Priorität einstellbar, mit denselben Regeln wie bei der Zielauswahl der Waffen (wenigste Lebenspunkte, verletzte Gegner, Fernkämpfer, Bosse, stationäre Ziele).
- Minions allgemein können eine Zielregel mitbringen, z. B. Minions, die Fernkämpfer priorisieren.

## 22. Waffenideen im Datenthema `[Idee]`

Passend zu den Gegnern als kaputte Daten:

- **Antivirus-Scan:** Aura um den Spieler.
- **Garbage Collector:** zieht Beute in der Nähe ein.
- **Debugger:** verlangsamt Gegner (Statuseffekt).
- **`kill -9`:** Einzelschuss mit hohem Schaden.

## 23. Parieren `[Geplant]`

- Parieren liegt auf einer eigenen Taste. Es ist eine aktive Fähigkeit des Spielers, keine Waffe.
- Es wirkt nur auf Projektile, die als parierbar markiert sind (Tag im Waffeneintrag, das das Projektil übernimmt). Flächen wie die Welle lassen sich nicht parieren.
- In der Grundform fängt eine gelungene Parade den Schaden ab, ohne Gegenangriff, etwa indem der Schild kurz aufgeladen wird.
- `[Idee]` Erweiterung: Eine gelungene Parade wirft das Projektil zum Angreifer zurück. Technisch wechselt das Projektil dabei Besitzer und `target_tags` und trifft danach über die normale Trefferprüfung, ohne Sonderlogik in `combat.py`.
- Parieren ist die Ausnahme, nicht das Hauptspiel. Vorbild ist der Mikiri-Konter in Sekiro: Gelegentlich kommen markierte Angriffe, die man besser pariert oder parieren muss, etwa verfolgende Projektile, denen man nicht ausweichen kann. Nicht gewollt ist ein Spiel, das wie Stellar Blade fast nur aus Parieren besteht.
- `[Idee]` Eine Hackergruppe, die auf Parieren spezialisiert ist: Ihre Mitglieder können alles parieren, auch unmarkierte Angriffe, aber mit doppelt so langer Abklingzeit, damit sich Paraden nicht aneinanderreihen lassen.

## 24. Offene Fragen zu Waffen

- Bewegungsangriffe für den Spieler: als aktive Fähigkeiten neben dem Parieren oder nur für Gegner?
- Katapult und Ziehen: Waffe, Bewegungsfähigkeit (Mobilitätsmodul) oder Kontrolleffekt?
- Gleiche Statuseffekte mehrfach auf einem Ziel: Dauer erneuern, stapeln oder nur den stärksten behalten?
- Projektile mit Zielpunkt statt Zielobjekt: eigene Klasse oder optionales `target` in `Projectile`?

---

# Teil IV – Darstellung, Sound und Technik

Dieser Teil hält die Grundsätze für Darstellung und Sound fest, sammelt, was technisch geplant oder als Idee notiert ist, und enthält in Abschnitt 30 den ausführlichen technischen Stand des Codes. `docs/architecture.md` im Repo ist die gekürzte Arbeitsgrundlage daraus.

## 25. Darstellung und Effekte

### Grundsätze `[Umgesetzt]`

- **Alles geglättet:** Spieler, Gegner und Projektile werden geglättet gezeichnet (Supersampling), Gegner und Projektile einmal vorgerendert. Nur das Hintergrundraster ist pixelgenau.
- **Formen statt Linien:** Alles Sichtbare wird aus gefüllten Formen gebaut, die übereinander liegen, nicht aus Linien. Linien treffen an den Ecken nicht sauber aufeinander und ragen halb über die Form hinaus.
- **Farbkonzept:** Angriffe von Gegnern sind warm (innen dunkles Rot, zum Rand Gold), Angriffe des Spielers kühl (Türkis mit Grünstich, nie reines Blau). Es gibt einen Projektilstil pro Seite; neue Waffen bekommen keine eigenen Farben, sondern einen der Stile. Ein dritter, metallischer Stil (Messing) für Patronenkugeln, die in Flugrichtung zeigen, ist für eine spätere Gegnerwaffe vorbereitet. Bei allem, was getroffen werden kann, ist der Rand deutlich heller als der Kern. Orange ist die Akzentfarbe des Spielers.
- **Effektbudget:** Effekte haben eine Rangfolge. Oben steht, was spielrelevant ist (angekündigte Angriffe, Treffer am Spieler), darunter Treffer an Gegnern, unten Kosmetik (Mündung, Schweif). Je weiter unten, desto dezenter; viele einzeln gute Effekte ergeben zusammen sonst nur Matsch. Gegnerprojektile dürfen deshalb satt und auffällig sein, die eigenen Schüsse bleiben dezenter.
- **Angekündigte Schüsse:** Während des Aufladens bildet sich die Kugel an der Mündung, beim Abfeuern entsteht eine weiche Druckwelle, im Flug zieht sie einen dezenten Schweif.

### Entwicklung des Farbkonzepts (06. bis 07.12.2026)

Aus dem Gespräch vom 06.12. und 07.12.2026, siehe Teil VII, C. Die Varianten in der Reihenfolge, in der sie besprochen wurden:

- `[Verworfen]` Spielerkugeln warm (Papayawhip), Gegnerkugeln in den Farben ihres Gegners (dunkle Füllung, heller Rand). Gegner und Kugel verschwimmen, „dann wird alles rosa“.
- `[Verworfen]` Eine feste Farbe für alle Gegnerkugeln (Vorbild NieR: Automata), fast weiß mit dunklem Rand. Der dunkle Rand ist auf dunklem Grund nicht zu sehen.
- `[Verworfen]` Gegnerkugeln mit radialem Verlauf von Weiß (oder Grau 150) innen nach Vollrot außen, dazu Gegner und Level schwarz-weiß, nur der Spieler farbig (die alten Systeme wirken alt). Dagegen: Die Lesbarkeit leidet, farbige Level hätten mehr Potenzial, einheitlich gefärbte Gegner unterscheiden sich nur noch über die Form.
- Wünsche, die geblieben sind: Der Spieler soll bunte Angriffe haben (z. B. ein gelber Blitz). Orange ist durch die Spitze des Spielers belegt. Grün wirkt nicht gefährlich, Rot ist zu knallig.
- `[Umgesetzt]` Warm gegen kühl (07.12.2026): Gegner innen dunkles Rot, zum Rand Gold; Spieler Türkis mit deutlichem Grünstich (Renés Vorschlag statt Weiß-Cyan). Unterscheidung über mehrere Kanäle zugleich (Farbton, Helligkeit, visuelles Gewicht); die Achse Blau gegen Gelb/Rot bleibt bei Rot-Grün-Schwäche erhalten.
- `[Idee]` Rand als Erkennungszeichen (Vorbild: Final Fantasy XIV): Der Rand eines Projektils sagt „Gegner“, innen ist jede Farbe erlaubt (Gift grün, Feuer rot). Damit wären Elementfarben auch für Gegnerangriffe möglich, ohne dass die Lesbarkeit leidet. Galt in der Besprechung als stärkste Idee; gewählt wurde vorerst warm gegen kühl.
- `[Umgesetzt]` Weicher dunkler Schatten statt hartem Comic-Rand, damit Projektile auch in hellen Leveln sichtbar bleiben (Renés Idee, 07.12.2026).
- Farbsehschwäche: vorerst nicht berücksichtigt, später eventuell ein Regler mit eigenem Farbsatz (siehe unten).
- `[Idee]` Leuchteffekte über additives Blending wie bei Geometry Wars, damit schlichte Formen weniger flach wirken (Gespräch vom 30.11.2026). Für Druckwelle und Schweif umgesetzt (`BLEND_ADD`).

### Geplant und Ideen

- `[Geplant]` Farbkonzept, Rest: Gegner und Level gedämpft; endgültige Farbe von Bit und Byte (die Form ist entschieden: Bit Quadrat, Byte Fünfeck); Elementfarben für Spielerangriffe (z. B. Gift grün) im Rahmen von warm gegen kühl.
- `[Idee]` Umschaltbarer Farbsatz bei Farbsehschwäche.
- `[Idee]` Slime-Hüpfen: Gegner federn beim Laufen leicht, Breite und Höhe ändern sich periodisch gegeneinander (gedrückt/gestreckt), dezent statt übertrieben. Geborgen, siehe Teil VII, B-06.
- `[Idee]` Dezenter Ring an der Mündung, der sich beim Abfeuern kreisförmig ausdehnt und ausblendet. Am 07.12.2026 aus der Roadmap genommen, als der Schweif kam; nicht umgesetzt, nicht ausdrücklich verworfen. Geborgen, siehe Teil VII, B-09.
- `[Geplant]` Hitstop: Das ganze Spiel hält für Sekundenbruchteile an, nur bei besonderen Momenten (erfolgreiches Parieren, Tod eines Bosses), nicht bei normalen Treffern.
- `[Geplant]` Fenster frei vergrößerbar und maximierbar, unter macOS ohne in den Vollbildmodus zu wechseln.
- `[Verworfen]` Hintergrundraster aus Box-Drawing-Zeichen: am 01.12.2026 ausprobiert und verworfen, der Grund ist nicht festgehalten. Aktiv ist „Memory dump“ aus Hex-Zeichen, „Space“ und „Technical“ sind als Varianten in `data/map_data.py` hinterlegt.
- `[Verworfen]` Pixelige Gegner (`ENEMY_RENDER_MODE = "pixel"`: kleiner zeichnen, ohne Glättung vergrößern). _Ersetzt durch „Alles geglättet“._ Der Modus bleibt im Code erhalten, falls er für einen Effekt gebraucht wird.

## 26. Sound und Musik `[Geplant]`

- **Grundlage ist das Event-System:** Ereignisse wie Treffer, Tod, Abschuss und Einschlag lösen Soundeffekte aus. Die Spiellogik kennt den Sound nicht, der Sound meldet sich für die Ereignisse an.
- **Soundeffekte prozedural selbst erzeugt:** Wellenform (Rechteck, Sägezahn, Rauschen), Hüllkurve und Tonhöhenverlauf werden mit `numpy` berechnet und über `pygame.mixer.Sound` abgespielt. Die Parameter stehen als Einträge in `game/data/` wie Waffen und Animationen. Jeder Sound ist dadurch eigen und kostenlos.
- **Musik:** Vorhandene KI-Prototypen werden selbst bearbeitet, auf Taktgrenzen geschnitten (ein Takt in 4/4 = 4 × 60 / BPM Sekunden), in Intro und Loop-Teil getrennt und um eigene Spuren ergänzt. Reine KI-Ausgabe ist nicht urheberrechtlich geschützt, erst die eigene Bearbeitung.
- `[Idee]` Einfache Chiptune-Spuren, prozedural erzeugt.

**Bisher geprüft (07.12.2026).** Aus dem Gespräch vom 07.12.2026, siehe Teil VII, C.

- KI-Musik von ElevenLabs: Die Stücke beginnen mitten im Beat und enden abrupt, sie lassen sich nicht nahtlos loopen. Den Loop-Schalter gibt es dort nur für Soundeffekte bis 30 s. Das Abo wurde gekündigt; ein paar Prototyp-Lieder sind brauchbar als Ausgangspunkt.
- Suno: Mit dem kostenlosen Plan nur nicht-kommerzielle Nutzung, kommerziell erst mit einem bezahlten Plan; ein späteres Abo lizenziert keine früheren Songs.
- Rechtslage: Reine KI-Ausgabe ist nicht urheberrechtlich geschützt (US Copyright Office, Januar 2025; in Deutschland verlangt § 2 Abs. 2 UrhG eine persönliche geistige Schöpfung). Schutz entsteht erst durch eigene Bearbeitung.
- Ziel: eigene Sounds, die nicht in anderen Spielen vorkommen; keine freien Sammlungen.
- Vorbilder für prozedurale Soundeffekte: sfxr, jsfxr, Bfxr, ChipTone (Wellenform, Hüllkurve, Tonhöhenverlauf aus Parametern).
- `[Idee]` Chiptune-Tracker wie Furnace oder BeepBox für eigene Musik; dafür muss das Handwerk erst gelernt werden.
- `[Idee]` Auftragsarbeit mit vertraglich exklusiven Nutzungsrechten (Buyout), z. B. über Fiverr; im Vertrag muss ausdrücklich „exclusive“ stehen.

## 27. Geplante Architektur `[Geplant]`

### Komposition statt Vererbung

- `Player` ist eine Hülle mit Position, Lebenspunkten, Begrenzung auf das Spielfeld, `update` und `draw`. Was einen Charakter ausmacht, bekommt er von außen übergeben.
- **Charakterdefinition als Daten:** Name, Grundwerte, Startausrüstung, Farbe, Form. Charaktere, die sich nur in Werten unterscheiden, brauchen keine eigene Klasse. Heute umgesetzt als `PLAYER_DEFINITION`.
- **Strategy-Muster** für austauschbares Verhalten:
    - Antrieb (Beine, Räder, Ketten, Schweben) als eigene Klassen mit gemeinsamer Methode. Er ist Teil der Ausrüstung.
    - Mobilitätsmodul ebenso als austauschbares Objekt.
    - Eine Strategy-Klasse wird erst eingeführt, wenn es die zweite Variante gibt.

### Werte und Modifikatoren

- Werte aus `config.py` und `data/` (Einträge samt ihren Standardwerten) sind Grundwerte und werden nie verändert.
- Endwert = (Grundwert + Summe der festen Boni) × (1 + Summe der Prozentboni).
- Ausrüstung, Meta-Progression, Modulschaden und spätere Run-Boni sind nur verschiedene Quellen für Modifikatoren.
- Regel: Grundwerte werden nur in `__init__` gelesen und Instanzattributen zugewiesen. Die Logik arbeitet ausschließlich mit `self.…`. So bleibt der spätere Umbau auf berechnete Werte auf eine Stelle beschränkt.

### Ereignisse

- Ereignisse werden als Objekte an einen zentralen **Event Bus** geschickt (Observer- bzw. Publish/Subscribe-Muster).
- Ein Ereignis hat einen Typ (z. B. `enemy_killed`, `player_damaged`, `shield_hit`) und trägt alle zugehörigen Daten als Attribute mit: Gegner, Position, Schadensquelle, Waffe, Zeitpunkt.
- Ein Trigger meldet sich für einen Ereignistyp an und besteht aus einer Bedingung und einer Wirkung.
- Ausgelöste Ereignisse kommen in eine **Warteschlange**, die einmal pro Logikschritt an einer festen Stelle abgearbeitet wird: nach der Trefferprüfung, im selben Schritt. Ereignisse, die beim Abarbeiten neu entstehen (Trigger lösen Trigger aus), kommen in die nächste Runde. Endlosschleifen legen dadurch keinen Schritt lahm. Ihr Tempo bestimmt die Abklingzeit jedes Triggers in Sekunden, nicht die Bildrate (09.12.2026, ersetzt die Fassung „im nächsten Frame“, A-011).
- **Regeln und Reaktionen (09.12.2026):** Regeln entscheiden über Spielzustand, den andere Regeln sofort brauchen (Schaden, Tod, Auffüllen, Parieren); sie laufen direkt in genau einer Methode, die danach ein Ereignis meldet. Reaktionen folgen aus einem Ereignis, ohne dass im selben Moment etwas von ihnen abhängt (Sound, Statistik, Kampflog, Fortschrittsleiste, Erfolge); sie melden sich beim Bus an. Trigger der Verkabelung ändern Spielzustand, aber gewollt über die Warteschlange.
- Zeitkritisches hängt an der Logik, nie an Rückmeldungen: Ein Parierfenster wird in der Logik festgelegt, der Sound ist nur Ankündigung. Wichtig ist, dass seine Verzögerung immer gleich ist (fester Puffer, feste Stelle der Abarbeitung), damit sich Spieler das Timing antrainieren können.
- Modulschaden, Fortschrittsleiste und Kill-Zähler hängen sich an Ereignisse.
- `[Idee]` Kampflog: Ein Zuhörer schreibt alle Ereignisse mit (Treffer mit Schaden und verbleibenden Lebenspunkten, Tod, Auffüllen bei unsterblichen Gegnern). Im Debug-Modus ist er auf dem Bildschirm mitlesbar, wie das Kampflog in WoW. Aus dem Gespräch vom 09.12.2026.
- Grundsatz (09.12.2026): Das Event-System ist die Grundlage für alles, was auf Ereignisse reagiert (Sound, Statistiken, Trigger, Fortschrittsleiste, Kampflog), nicht nur für Sound. Ein Ereignis meldet, was passiert ist; die Spielregel selbst (z. B. Tod oder Auffüllen in `take_damage()`) bleibt in genau einer Methode.
- `[Idee]` Auch Animationen und Effekte (Treffer, Tod, Ankündigungen) laufen über das Event-System. Heute ruft `Enemy.die()` seine Effekte direkt auf. Geborgen, siehe Teil VII, B-09.
- Jede Zustandsänderung läuft über genau eine Methode (`take_damage()`, `die()`), nie über `kill()` direkt im Game Loop. `take_damage()` bekommt neben dem Betrag auch die Quelle.

#### Umsetzung `[Umgesetzt]` (10.12.2026)

- **Event Queue** nach Nystrom in der Broadcast-Variante: Jeder Zuhörer eines Typs bekommt jede Meldung dieses Typs. `game/systems/events.py` hält `queue` (Liste der wartenden Meldungen) und `subscribers` (Dictionary: Typ → Liste von Funktionen). `add_event(event_type, data)` hängt eine Meldung an, `add_subscriber(event_type, function)` meldet eine Funktion für einen Typ an, `call_subscribers()` läuft einmal pro Logikschritt direkt nach `check_hits()`. Es arbeitet nur die Meldungen ab, die beim Aufruf in der Queue stehen (Kopie, dann leeren), und ruft für jede Meldung alle angemeldeten Funktionen ihres Typs mit den Daten auf; ohne Zuhörer wird die Meldung übersprungen. Meldungen, die dabei neu entstehen, kommen beim nächsten Aufruf dran (getestet).
- **Form einer Meldung**, präzisiert die beiden ersten Punkte dieses Abschnitts: kein Objekt mit Attributen, sondern ein Tupel aus Typ (String) und Daten (Dictionary). Nur der Typ ist bei allen Meldungen gleich; das Dictionary nimmt beliebig viele Werte auf, deshalb reicht eine Funktion mit zwei Parametern für jede Art von Meldung. Das betroffene Objekt steht einheitlich unter `"target"`. Werte, die sich bis zur Verarbeitung noch ändern können (z. B. Lebenspunkte), kommen als Zahl hinein, Objekte als Referenz.
- **Abgewogen:** Meldung beim Sender fertig bauen (ein Dictionary mit `"type"`) oder im Bus aus Typ und Daten zusammensetzen (Kapselung wie bei Nystroms `playSound()`). Gewählt: Typ und Daten getrennt übergeben, als Tupel gespeichert. Der Vorteil der Kapselung gilt nur für Werte, die der Bus selbst kennt (z. B. eine Schrittnummer); Werte vom Sender müssen in beiden Varianten an jedem Sender ergänzt werden.
- **Namen** nach dem, was die Funktionen tun: `add_event`, `add_subscriber`, `call_subscribers`. Verworfen wurden `emit`, `publish`, `notify`, `send` (es wird nichts verschickt, sondern an eine Liste angehängt) und `process` (sagt nicht, was verarbeitet wird; zuletzt auch `process_events`, `deliver_events`, `dispatch_events`). Die Namen `subscribe`, `emit`, `process` aus der Roadmap sind damit ersetzt. Die Datei heißt weiter `events.py`, weil sie sammelt, anmeldet und verteilt; `event_queue.py` wäre zu eng. Keine Unterstriche vor Namen auf Modulebene, wie in `randomness.py`.
- **Gemeldete Ereignisse** (Stand 10.12.2026): `hit` (Gegner und Spieler: `target`, `amount`, `source`, `health`), `hit_ignored` (Spieler während der Unverwundbarkeit, mit `reason`), `healed` (Spieler, `amount` ist der tatsächlich gewonnene Betrag), `refilled` (unsterblicher Gegner, mit `reason` `"immortal"`), `died` (in `die()`; der Spieler hat dafür eine eigene `die()`, die auch „Game over!“ ausgibt), `fired` (`Weapon.fire()` direkt nach dem Erzeugen des Projektils: `owner`, `weapon`, `target`, `projectile`), `spawned` (am Ende von `Enemy.__init__`, deckt Spawner, Zerfall in Bits und platzierte Gegner ab), `expired` (Ende der Lebensdauer von `Bullet` und `Wave`). Über das Projektil lassen sich `fired` und `hit` einander zuordnen (z. B. für eine Trefferquote).
- **Regeln** in `docs/architecture.md`, Abschnitt Ereignisse: Jedes Ereignis wird gemeldet, auch abgewehrte und ignorierte Treffer und später Treffer an Deko-Objekten. Erfassen und Anzeigen sind getrennt: Die Queue fängt alles auf, was sichtbar wird, entscheiden die Zuhörer. Gemeldet wird an genau einer Stelle, nach der Zustandsänderung und vor ihren Folgen. Die meldende Methode kennt keine Zuhörer. Was eine frühere Meldung enthält, steht in der folgenden nicht noch einmal: `died` nennt keinen Angreifer, der steht im `hit` direkt davor (wie im Kampflog von WoW). Eine Statistik, die tödliche Treffer auswertet, meldet sich deshalb für beide Typen an.
- `[Verworfen]` Laufende Zustände (Bewegung, Zielen) hinter einem Schalter in `config.py` melden. _Ersetzt am selben Tag:_ Laufende Zustände werden nicht gemeldet, weil keine Reaktion daran hängt und 120 Meldungen pro Sekunde und Objekt niemand braucht. Nachvollziehbar werden Abläufe über aufgezeichnete Eingaben (fester Zeitschritt, `LOGIC_SEED`), wie Replays seit jeher arbeiten. Gemeldet werden die einmaligen Ereignisse darum herum: Ziel gewählt (`target_selected`), später Bereich betreten, Dash, Rückstoß. Archiv A-015.
- `[Umgesetzt]` **Kampflog im Terminal:** `game/systems/combat_log.py`, eine Funktion pro Typ, die eine englische Zeile ausgibt (z. B. „Player hits Byte (player_rifle): 1 damage, 2 health left“, „Byte refilled to 3 health (immortal)“). `start_combat_log()` meldet sie an und wird in `run_game()` vor `game_loop()` aufgerufen. Gegner heißen nach ihrem Eintrag, alles andere nach seiner Klasse. `[Geplant]` Anzeige im Spiel im Debug-Modus.
- `[Umgesetzt]` `LOG_RAW_EVENTS` in `config.py` (standardmäßig `False`, hieß zuerst `PRINT_EVENTS`): `call_subscribers()` gibt jede Meldung zusätzlich roh aus, mit allen Typen und allen Daten. Archiv A-015.
- Der Kampflog ist auch ein Werkzeug zum Debuggen: Er zeigt, was in welcher Reihenfolge passiert ist, und mit festem `LOGIC_SEED` entsteht derselbe Log erneut. Über ihn fiel am 10.12.2026 auf, dass der Spieler bei 0 Lebenspunkten im Spiel bleibt und bei jedem weiteren Treffer erneut `died` meldet; das löst sich mit einem echten Game over (Teil VII, B-05).
- `[Idee]` Kampflog zusätzlich in eine Datei im Projektordner schreiben, damit er nach dem Spiel noch lesbar ist; laufende Nummern an Objekten, damit gleichnamige Gegner und Geschosse unterscheidbar sind.
- `[Idee]` `start_combat_log()` über ein Dictionary Typ → Funktion und eine Schleife, wie `EFFECTS`, statt einer Zeile pro Typ.
- **Nachtrag vom Nachmittag (10.12.2026):**
    - Neue Meldungen: `target_selected` (Waffe, beim Beginn des Aufladens, je Ziel: `owner`, `weapon`, `target`, `charge_time`) und `weapons_switched` (Spieler, `active`). Pro Schuss entstehen damit `target_selected`, `fired`, `hit`.
    - `hit_ignored` ist mit der Unverwundbarkeit entfallen; die Meldung kommt zurück, sobald etwas einen Treffer abwehren kann (z. B. der Schild).
    - `[Umgesetzt]` Kampflog im Spiel: im Debug-Modus eine Box unten links mit halbtransparentem schwarzem Hintergrund. Größe, Schrift, Farbe, Abstand und Deckkraft stehen in `config.py` (`COMBAT_LOG_WIDTH`, `COMBAT_LOG_HEIGHT`, `COMBAT_LOG_FONT_SIZE`, `COMBAT_LOG_COLOR`, `COMBAT_LOG_MARGIN`, `COMBAT_LOG_BACKGROUND`, `COMBAT_LOG_PADDING`). Gezeigt werden so viele der neuesten Zeilen, wie in die Höhe passen; zu lange Zeilen werden abgeschnitten. `write_line()` schreibt ins Terminal und merkt sich die Zeile, `draw_combat_log()` zeichnet die Box.
    - `[Umgesetzt]` `DEBUG_SHOW_WEAPON_RANGE` in `config.py`: Reichweitenring der Spielerwaffen im Debug-Modus ein- und ausschalten.

### Spielschleife und Zeit `[Umgesetzt]` (09.12.2026)

Umgesetzt am 09.12.2026: fester Zeitschritt (`LOGIC_RATE` 120, `MAX_LOGIC_STEPS` 8), Zeitvorrat, getrennter Zufall (`systems/randomness.py`, `LOGIC_SEED`), interpoliertes Zeichnen einschließlich der Drehung des Spielers. Geprüft: Mit festem Startwert ist der Ablauf exakt wiederholbar; Bewegung wird bei 144 Bildern pro Sekunde gleichmäßig gezeichnet. Replays selbst sind noch nicht gebaut. `[Idee]` Teleport ohne Interpolation: Bei einem Sprung wird `previous_position` auf die neue Position gesetzt, sonst sieht man den Spieler über die Map gleiten.

- **Fester Zeitschritt:** Die Spiellogik läuft in gleich großen Schritten, `LOGIC_RATE` = 120 pro Sekunde (8,33 ms pro Schritt), unabhängig von der Bildrate. Jeder Durchgang der Schleife misst die vergangene Zeit, addiert sie auf einen Zeitvorrat, führt so viele Logikschritte aus, wie hineinpassen (bei 60 Hz zwei, bei 144 Hz mal keinen, mal einen, bei 30 FPS vier) und zeichnet dann einmal. Gewartet wird über VSync; `clock.tick()` misst nur.
- **Warum 120:** Schnelle Kugeln legen pro Schritt nur halb so viel Strecke zurück wie bei 60, Treffer werden genauer und Durchtunneln seltener; Eingaben und Ketten reagieren in 8 statt 17 ms. Auf einem 120-Hz-Monitor genau ein Schritt pro Bild. Das Spiel soll auf schwachen Rechnern laufen; ob 120 trägt, zeigt der Stresstest.
- **Werte in Sekunden, nie in Schritten:** Alle Zeiten und Geschwindigkeiten stehen in Sekunden und px/s, die Logik rechnet mit der Schrittlänge `1 / LOGIC_RATE`. Dadurch bleibt `LOGIC_RATE` jederzeit änderbar, ohne dass sich das Tempo des Spiels ändert. Beispiel: Eine Abklingzeit von 0,1 s sind bei 120 Schritten 12, bei 240 Schritten 24 Schritte; würde sie als „12 Schritte“ gespeichert, feuerte die Waffe bei 240 doppelt so schnell.
- **Gegenbeispiel Factorio:** Festes 60 UPS, Animationen und Abläufe in Schritten von 1/60 s gezählt; mehr als 60 Bilder pro Sekunde und ein anderer Takt sind deshalb nicht mehr möglich, ohne Animationen neu zu erstellen.
- **Interpolation beim Zeichnen:** Jedes Objekt merkt sich seine Position vor dem letzten Logikschritt; gezeichnet wird zwischen vorletzter und letzter Position, im Verhältnis `alpha = Zeitvorrat / Schrittlänge`. Ohne Interpolation ruckelt die Bewegung bei jeder Bildrate, die nicht zu den Logikschritten passt (80, 100, 144 Hz). Betrifft nur das Zeichnen, nie die Logik.
- **Überlast („spiral of death“):** Dauert ein Logikschritt länger als 8,33 ms, fällt die Logik immer weiter zurück. Abhilfe: Obergrenze für Logikschritte pro Bild; das Spiel wird dann unter Last kurz langsamer, statt einzufrieren.
- **Wiederholbarkeit als Ziel:** Replays (Eingaben aufzeichnen, Run exakt nachspielen), wiederholbare Tests und die Möglichkeit für späteren Mehrspieler. Voraussetzungen: fester Zeitschritt, feste Reihenfolge der Abarbeitung, Zufall der Spiellogik nur aus einem Generator mit festem Startwert. Rein optischer Zufall (Partikel, Schweif, Formphase) bekommt einen eigenen Generator, damit er die Zufallsfolge der Logik nicht verschiebt. Ein Replay gilt nur für den `LOGIC_RATE`, mit dem es aufgezeichnet wurde. Stand 09.12.2026: Zufall der Logik in `spawner.py` und `effects.py`, optischer Zufall in `animation.py`, `charge_display.py` und im Schweif in `projectile.py`; das Hintergrundraster nutzt schon einen Generator mit festem Startwert.

### Objekte, Systeme und Kampfregeln `[Umgesetzt]` (10.12.2026)

Aus dem Gespräch vom 10.12.2026, ausgelöst durch zwei Kopien derselben Regel: `Player.take_damage()` begrenzt die Lebenspunkte nach unten auf 0, `Enemy.take_damage()` nicht (Kampflog: „5 damage, -2 health left“).

- **Objekt und System:** Ein Objekt hält, was etwas ist (Werte, Zustand), und wie es aussieht (`draw`). Ein System enthält Regeln, wie Dinge miteinander interagieren; sie gelten für alle Objekte mit den passenden Attributen und entscheiden nie über den Typ, wie `can_hit()` heute schon. Dass in `Enemy` am Ende fast nur Zustand und Zeichnen stehen, ist gewollt.
- **Kampfregeln an einer Stelle:** Schaden, Heilung, Unsterblichkeit, Unverwundbarkeit und Tod werden Funktionen in `systems/combat.py` statt Methoden in jeder Klasse, mit den Meldungen `hit`, `hit_ignored`, `healed`, `refilled` und `died` an einer Stelle. Dieselbe Regel gilt für Spieler, Gegner, Bosse, zerstörbare Deko, Kameras oder Portale. Eine Methode in einer Unterklasse neu zu schreiben lohnt nur, wenn sie sich dort anders verhält; das ist hier nicht der Fall. Dass `combat.py` dadurch wächst, ist kein Grund für eine eigene Datei, eine Doppelung schon.
- **Schaden hängt nicht am Projektil:** Lebensverlust gibt es auch ohne Treffer (Gefahrenzonen, Schaden über Zeit, Fallschaden). Die Schadensfunktion kann jeder aufrufen: Projektil, Zone, Effekt.
- **Unterschiede werden Daten:** Trefferblitz als Attribut, das gesetzt wird; Game over des Spielers als Effekt in `on_death`, wie der Zerfall des Bytes in Bits.
- **Begriffe:** Zum Kampf gehören Zugehörigkeit (eine Eigenschaft: Tags am Objekt; was daraus folgt, entscheidet die Regel), Treffer erkennen, Lebenspunkte und Ausscheiden. **Unsterblich** (`immortal`, aus den Daten) füllt die Lebenspunkte auf statt zu sterben. **Unverwundbar** ignoriert Treffer; heute gibt es das nur beim Spieler als Timer nach einem Treffer. `[Idee]` Unverwundbarkeit als allgemeiner Zustand für alle Objekte.
- `[Verworfen]` Gemeinsame Elternklasse (z. B. `Entity`) für alles, was Schaden nehmen kann. Vererbung wurde bewusst flach gehalten, weil viele Schichten unübersichtlich werden und unerwartete Fehler bringen.
- `[Verworfen]` Komponente `Health` (Nystrom, Kapitel „Component“): eine kleine Klasse mit Lebenspunkten, `take_damage()` und `die()`, die jedes Objekt hält. Zweitbeste Lösung; mehr Umbau (`self.health.current` statt einer Zahl) und eine Art Baustein, die es im Projekt sonst nicht gibt.
- `[Verworfen]` Vollständiges Entity Component System (Objekte nur noch Nummern, Daten in getrennten Tabellen, Systeme laufen über die Tabellen). Pygame setzt Objekte voraus (`Sprite`, `Group`, `kill()`, `containers`, Zeichnen über Gruppen), und der Hauptvorteil, Daten am Stück im Speicher, bringt in reinem Python kaum etwas. Gewählt ist der Mittelweg: Objekte halten Daten und Aussehen, Regeln stehen in Systemen.
- Steht in `docs/ROADMAP.md` unter „Danach“. Wenn es umgesetzt ist, ändert sich in `docs/architecture.md` der Trefferablauf: Die Regel entscheidet, das Ziel liefert die Werte.
- **Umsetzung (10.12.2026):** `take_damage(target, amount, source)`, `heal(target, amount)` und `die(target)` in `systems/combat.py`; im Dateikopf steht, welche Attribute ein Objekt braucht (`health`, `max_health`, `immortal`, `hit_time`, `on_death`, `remove_on_death`). `Player` und `Enemy` haben keine eigenen Kopien mehr. Neue Werte in `data/`: `remove_on_death` (Gegner `True`, Spieler `False`), beim Spieler `immortal` und `on_death` mit dem neuen Effekt `game_over` (gibt vorerst „Game over!“ aus). Lebenspunkte fallen nie unter 0. `docs/architecture.md` hat dazu die Regeln „Objekte und Systeme“ und „Kampfregeln an einer Stelle“, der Trefferablauf ist angepasst. Die Unverwundbarkeit nach einem Treffer ist am selben Tag entfallen (Abschnitt 3).

### Eingabe über Aktionen `[Geplant]` (10.12.2026)

Aus dem Gespräch vom 10.12.2026. Tasten werden heute an zwei Stellen direkt abgefragt: einmal gedrückte (E, Q) in der Ereignisschleife von `game_loop.py`, gehaltene (W A S D) in `Player.get_facing()`.

- **Command-Muster** (Nystrom, „Game Programming Patterns“, Kapitel „Command“): Eine Taste löst nicht direkt Code aus, sondern wird auf eine benannte Aktion abgebildet; die Aktion wird an anderer Stelle ausgeführt.
- Belegung als Daten in `data/input_data.py` (Aktion → Taste), Übersetzen der Eingabe in `systems/input.py` (einmal gedrückt → Liste von Aktionen; gehalten → Bewegungsrichtung), Ausführen über ein Dictionary Aktion → Funktion wie `EFFECTS`. Kein Code außer `input.py` kennt eine Taste.
- Gründe: Replays zeichnen die Aktionen an genau dieser Stelle pro Logikschritt auf; ein Controller ist nur eine weitere Belegung derselben Aktionen (Ziel aus Abschnitt 8); Tasten lassen sich ohne Code umbelegen.
- Wird als Lernaufgabe von René selbst umgesetzt (Aufgabe 14), steht in `docs/ROADMAP.md` unter „Aktuell“.

### Statuseffekte und Bewegung

- Statuseffekte hängen am Objekt und werden mit `dt` aktualisiert (Abschnitt 20).
- Die Bewegung eines Objekts fragt künftig am Besitzer ab, ob und wie schnell er sich bewegen darf. Waffen (`is_rooting()`) und Effekte beantworten diese Frage gemeinsam.

## 28. Weitere technische Vorhaben `[Geplant]`

- **Räumliches Raster (Broad Phase):** nötig, sobald die Gegnerzahlen steigen, weil `separate()` und `check_hits()` heute alle gegen alle prüfen.
- **Tunneling:** Sehr schnelle Projektile können durch dünne Ziele hindurchspringen; beim Einschlagwinkel (Abschnitt 12) wird dafür ohnehin die Position im vorigen Frame gebraucht.
- `[Idee]` **FPS-Anzeige im Debug-Modus und Stresstest** mit vielen Gegnern, sobald Performance ein Thema wird. Geborgen, siehe Teil VII, B-10.
- `[Idee]` **Web-Version** über pygbag und GitHub Pages. Geborgen, siehe Teil VII, B-10.
- **Sichtlinie (Line of Sight):** eigene Prüfung bei der Zielwahl, pro Waffe abschaltbar (z. B. Aura durch Wände). `line_of_sight` steht schon im Waffeneintrag, wird aber erst mit Wänden geprüft.

## 29. Klassendiagramm (Ziel)

Namen von Klassen, die es noch nicht gibt, sind Platzhalter. Gegner- und Waffentypen bleiben Einträge in `data/` und werden keine Unterklassen. Den aktuellen Stand beschreibt `docs/architecture.md`.

```mermaid
classDiagram
    direction TB

    class GameObject {
        position
        shape
        effects
        can_move()
        can_act()
        speed_multiplier()
    }

    class Player {
        health
        weapons
        drive
        mobility
        take_damage(amount, source)
    }
    class Enemy {
        health
        ai
        weapons
        take_damage(amount, source)
        die()
    }

    class Drive {
        <<Strategy>>
        move(player, dt)
    }
    class Legs
    class Wheels
    class Tracks
    class Hover

    class MobilityModule {
        <<Strategy>>
        activate(player)
    }

    class AI {
        <<Strategy>>
        update(dt)
    }
    class Chaser
    class Ranger
    class Idle

    class Weapon {
        owner
        target_rule
        update(dt)
    }
    class TargetRule {
        <<Strategy>>
        select(weapon)
    }

    class Projectile {
        damage
        source
        on_hit(target)
    }
    class Bullet
    class Wave
    class Beam
    class Explosion

    class StatusEffect {
        duration
        blocks_movement
        blocks_actions
        speed_factor
        update(dt)
    }

    class Animation {
        <<ohne Hitbox>>
    }

    class DeathEffect {
        <<Funktion>>
        effect(owner, values)
    }

    class Stat {
        base
        modifiers
        value()
    }
    class Modifier {
        flat
        percent
        source
    }

    class EventBus {
        subscribe(event_type, handler)
        emit(event)
        process()
    }
    class Event {
        type
        data
    }
    class Trigger {
        event_type
        condition
        effect
        cooldown
    }

    GameObject <|-- Player
    GameObject <|-- Enemy
    GameObject <|-- Projectile
    GameObject <|-- Animation
    Projectile <|-- Bullet
    Projectile <|-- Wave
    Projectile <|-- Beam
    Projectile <|-- Explosion
    Drive <|.. Legs
    Drive <|.. Wheels
    Drive <|.. Tracks
    Drive <|.. Hover
    AI <|.. Chaser
    AI <|.. Ranger
    AI <|.. Idle

    GameObject o-- StatusEffect : effects
    Player o-- Weapon : weapons
    Player o-- Drive : drive
    Player o-- MobilityModule : mobility
    Enemy o-- Weapon : weapons
    Enemy *-- AI : ai
    Enemy o-- DeathEffect : on_death
    Weapon *-- TargetRule : target_rule
    Weapon ..> Projectile : creates
    Projectile ..> StatusEffect : applies
    Stat o-- Modifier
    Weapon --> Stat : stats
    Player --> Stat : stats
    EventBus o-- Trigger
    EventBus ..> Event : dispatches
    Enemy ..> EventBus : enemy_killed
    Player ..> EventBus : player_damaged
    Projectile ..> EventBus : projectile_hit
```

## 30. Technischer Stand

Vollständige Fassung von `docs/architecture.md` vom 09.12.2026, bevor die Datei im Repo auf das Nötigste für die Arbeit gekürzt wurde. Überschriften sind um zwei Ebenen herabgesetzt, sonst Wortlaut. Ändert sich der Code, wird dieser Abschnitt bei Gelegenheit nachgezogen; die alte Fassung kommt dann ins Archiv.

### Architektur

#### Projektstruktur

```
main.py                       Einstiegspunkt, ruft run_game() auf
game/
  config.py                   allgemeine Grundwerte: Debug, Start-Map, Fenster, Grafik, Raster, Kamera, Assets
  game_loop.py                Initialisierung, Sprite-Groups, Spielschleife
  data/                       nur Definitionen (Dictionaries), keine Logik
    enemy_data.py             ENEMY_DEFAULTS, ENEMY_DEFINITIONS
    weapon_data.py            WEAPON_DEFAULTS, WEAPON_DEFINITIONS: Waffen samt allen Werten ihrer Projektile
    projectile_style_data.py  PROJECTILE_STYLE_DEFAULTS, PROJECTILE_STYLES: Aussehen der Projektile (Gegner warm, Spieler kühl)
    player_data.py            PLAYER_DEFAULTS, PLAYER_DEFINITION
    map_data.py               MAP_DEFAULTS, MAP_DEFINITIONS
    animation_data.py         ANIMATION_DEFAULTS (je Typ), ANIMATION_DEFINITIONS: Voreinstellungen für Animationen (z. B. crumble_small)
  objects/                    alles, wovon es Instanzen im Spiel gibt
    game_object.py            GameObject: Basisklasse mit Anmeldung in den Groups, Position, Form, Kollision
    player.py                 Player
    enemy.py                  Enemy: baut sich aus einem Eintrag in ENEMY_DEFINITIONS
    weapon.py                 Weapon: baut sich aus WEAPON_DEFINITIONS, Takt, Reichweite, Zielwahl, erzeugt Projektile
    charge_display.py         ChargeDisplay: Zeichnen einer Waffe während des Aufladens (Ziellinie, entstehende Kugel, einfliegende Stücke)
    projectile.py             Projectile (Basis), Bullet, Wave; PROJECTILES ordnet projectile_type der Klasse zu
    animation.py              Animation: Partikel ohne Hitbox (z. B. Zerbröseln beim Tod), kein GameObject
    blast.py                  Blast: weiche Druckwelle an der Mündung beim Abfeuern, kein GameObject
    haze.py                   Haze: weicher Hauch, aus dem der Schweif der Kugeln besteht, kein GameObject
    map.py                    Spielfeld mit festen Grenzen, cell_center(): Mitte einer Rasterzelle in Weltkoordinaten
  systems/                    Werkzeuge und Logik über viele Objekte
    shapes.py                 Formen ohne Position, collide() für jede Form gegen jede Form
    camera.py                 Camera: folgt dem Spieler, liefert den Offset fürs Zeichnen
    grid.py                   Hintergrundraster aus Zeichen
    spawner.py                erzeugt Gegner außerhalb des Bildschirms
    collision.py              Körper schieben: separate() (Gegner untereinander), block_player() (Spieler gegen Gegner)
    combat.py                 can_hit(): Trefferregel, check_hits(): zentrale Trefferprüfung
    ai.py                     KI-Klassen (Bewegung, liest Waffenzustand), AI_TYPES ordnet ai_type der Klasse zu
    effects.py                Effekte bei Ereignissen (z. B. on_death), EFFECTS ordnet den Namen der Funktion zu
    presets.py                get_preset(): Animations-Voreinstellung holen, Typ prüfen, auf Standardwerte legen; get_style(): Projektilstil auf Standardwerte legen
    definitions.py            with_defaults(): Eintrag aus data/ auf seine Standardwerte legen, unbekannte und fehlende Schlüssel melden
    graphics.py               soften(): Weichzeichnen durch Verkleinern und geglättetes Vergrößern; draw_filled(); get_projectile_image(): vorgerenderte Projektilbilder
assets/                       Schriften, Grafiken, Sounds
tests/
  smoke_test.py               Rauchtest: Spiel ohne Fenster eine Minute Spielzeit laufen lassen, schlägt bei Absturz fehl
```

Drei Ordner, ohne Unterordner: `data/` enthält nur Definitionen für Inhalte (Gegner, Waffen, Spieler, Maps). `objects/` enthält alles, wovon es Instanzen im Spiel gibt. `systems/` enthält alles andere. Neue Gegner und Waffen sind Einträge in `data/`, keine neuen Klassen. `config.py` enthält nur allgemeine Grundwerte.

Alle Imports sind absolut und gehen vom Projektordner aus (`from game.systems.shapes import Rectangle`). Gestartet wird mit `uv run main.py` aus dem Projektordner.

#### Spielschleife

Pro Frame:

1. Events verarbeiten (Fenster schließen; im Debug-Modus heilt `Q` den Spieler um 10)
2. `updatable.update(dt)`: Bewegung und Logik aller Objekte; KI und Waffen werden vom Besitzer aufgerufen
3. `separate(enemies)`: überlappende Gegner auseinanderschieben
4. `block_player(player, enemies)`: Gegner können den Spieler nicht verschieben; läuft er in sie hinein, schiebt er sie mit halber Geschwindigkeit
5. `check_hits(projectiles, GameObject.all_objects)`: zentrale Trefferprüfung
6. Kamera folgt dem Spieler, Offset berechnen
7. Zeichnen: Raster, dann die Anzeigen aller Waffen unter den Objekten (`Weapon.draw()` → `ChargeDisplay.draw()`: Ziellinie), dann `drawable` nach Ebenen: Map, Druckwellen, Projektile und Schweif-Hauche auf 0 (in dieser Reihenfolge, weil innerhalb einer Ebene in Erzeugungsreihenfolge gezeichnet wird), Gegner und Spieler auf 1, Animationen auf 2, dann die Anzeigen aller Waffen über den Objekten (`Weapon.draw_front()` → `ChargeDisplay.draw_front()`: entstehende Kugel)
8. Bild anzeigen, `dt` aus `clock.tick()`

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`.

#### Sprite-Groups

Jede Klasse hat ein Klassenattribut `containers`. Neue Exemplare tragen sich darüber automatisch in ihre Groups ein. Unterklassen erben es. `kill()` entfernt ein Objekt aus allen Groups.

- `updatable`: alles mit `update(dt)`, auch `Spawner` und `Animation`, die keine `GameObject`s sind
- `drawable`: alles mit `draw(screen, offset)`, als `LayeredUpdates` (Ebene über `_layer`)
- `enemies`: Gegner
- `projectiles`: Kugeln, Wellen und alle anderen Projektile
- `GameObject.all_objects`: jedes `GameObject`, unabhängig von `containers`; daraus wählen Waffen und Trefferprüfung ihre Ziele

#### Koordinaten und Darstellung

- Spiellogik rechnet in Weltkoordinaten, nur `draw()` rechnet mit dem Kamera-Offset in Bildschirmkoordinaten.
- `GameObject.velocity`: Bewegung im letzten Frame in px/s. `Enemy` und `Player` setzen sie in `update()` aus der Positionsänderung.
- Gezeichnet wird bei gerundeter Position plus ganzzahligem Offset, damit nichts gegeneinander zittert.
- Der Spieler wird jeden Frame geglättet neu gezeichnet (Supersampling), weil er sich dreht.
- Gegner werden einmal pro Aussehen vorgerendert und danach nur noch geblittet (`Enemy.images`). Der Schlüssel ist `image_key` aus Form, Maßen und Farben: Gleich aussehende Gegner teilen sich ein Bild, ein umgefärbter Gegner (z. B. über `changed` im Testraum) bekommt ein eigenes. `ENEMY_RENDER_MODE` in `config.py` wählt `"smooth"` (wie der Spieler, entschieden und Standard) oder `"pixel"` (kleiner zeichnen, ohne Glättung vergrößern, Pixelgröße `ENEMY_PIXEL_SIZE` für alle Gegner gleich). `"pixel"` ist als Darstellung verworfen und bleibt nur als Option für spätere Effekte erhalten.
- Projektile werden einmal pro Form und Stil vorgerendert (`get_projectile_image()` in `systems/graphics.py`, Supersampling `PROJECTILE_SUPERSAMPLING`): weicher Schatten, radialer Verlauf aus gestapelten, mit `shrink()` verkleinerten Formen, weichgezeichneter Glanzpunkt oben links. Schrumpfende Projektile (Auflösen, Formphase) skalieren das fertige Bild. Mit `projectile_tail` > 0 (nur bei Kreisen) wird das Projektil zur Patronenkugel: vorne die runde Spitze, dahinter ein Körper von `projectile_tail` Radien mit flachem Ende. Hitbox ist nur der Kreis in der Spitze, also der Teil, der trifft; die Form selbst dreht sich nicht, nur das Bild. Es zeigt in Flugrichtung, gedreht wird in Schritten von `PROJECTILE_ANGLE_STEP` Grad, jedes Bild einmal pro Winkel zwischengespeichert. Der Glanzpunkt kommt erst nach dem Drehen dazu, das Licht fällt so immer von oben links. Das Raster wird pixelgenau gezeichnet.
- Der Rand von Gegnern besteht aus zwei gefüllten Formen: die volle Form in der Randfarbe, darüber die um `ENEMY_LINE_WIDTH` geschrumpfte Form (`shrink()` in `shapes.py`) in der Füllfarbe. Der Rand liegt dadurch ganz innerhalb der Hitbox.
- Trefferfeedback: Ein getroffener Gegner wechselt für `HIT_FLASH_DURATION` seine Farben. Das Bild dafür wird wie das normale einmal pro Aussehen vorgerendert und ersetzt es während des Effekts. Ein neuer Treffer startet den Effekt neu. `HIT_FLASH_MODE` wählt die Art:
    - `"swap"` (Standard): Rand und Kern tauschen ihre Farben.
    - `"invert"`: Jede Farbe `c` wird zu `255 - c`.
    - `"fixed"`: Rand in `HIT_FLASH_BORDER_COLOR`, Kern in `HIT_FLASH_CORE_COLOR`, für alle Gegner gleich.
- Farbregel: Bei allem, was getroffen werden kann (Gegner, Destructibles), ist der Rand deutlich heller als der Kern. Sonst ist der Farbtausch beim Treffer kaum zu sehen. Weitere Regeln im Abschnitt „Farbkonzept“.
- Der Spieler ist ein Sechseck, seine Hitbox ist der Inkreis. Er ist das einzige Objekt, das sich dreht.

#### Farbkonzept

Verbindliche Quelle für Farben. Kommentare in `data/` verweisen hierher.

- **Freund und Feind über warm und kühl:** Angriffe von Gegnern sind warm (innen dunkles Rot, zum Rand Gold: glühende Energiekugel mit hellem Rand), Angriffe des Spielers kühl (Türkis mit deutlichem Grünstich, nie reines Blau; heller Kern). Projektile unterscheiden sich sonst über Form und Verhalten, nicht über weitere Farben.
- **Ein Stil pro Seite:** `PROJECTILE_STYLES` in `data/projectile_style_data.py` hat die Stile `"enemy_orb"` und `"player_orb"` (Namen wie bei den Waffen `<seite>_<aussehen>`); jede Waffe nennt ihren Stil in `projectile_style`. Der Stil liefert auch die Farbe von Schweif, Bröseln und Einschlag (`color`) und die helle Tönung der Effekte um den Schuss (`effect_color`: einfliegende Stücke, Druckwelle). Neue Waffen bekommen keine eigenen Farben, sondern einen der Stile.
- **Messing (`"enemy_brass"`):** dritter, warmer Stil für Patronenkugeln (`projectile_tail`), metallisch statt glühend: helles Messing in der Mitte, dunkles am Rand, kräftiger Glanzpunkt. Vorgesehen für eine spätere Gegnerwaffe, zurzeit von keiner Waffe benutzt.
- **Gewichtung nach dem Effektbudget:** Gegnerprojektile sind spielrelevant und dürfen satt und auffällig sein, die eigenen Schüsse sind Rückmeldung und bleiben dezenter.
- **Helle Level:** Jedes Projektil hat einen weichen, dunklen Schatten (`shadow`). Auf dunklem Grund ist er unsichtbar, auf hellem Grund trennt er das Projektil vom Hintergrund. Kein harter Comic-Rand.
- **Plastizität:** Radialer Verlauf von `center_color` zu `edge_color` und ein weicher Glanzpunkt oben links (`highlight`).
- **Gegner und Spieler:** Rand deutlich heller als der Kern (siehe Farbregel oben). Orange ist die Akzentfarbe des Spielers (Spitze des Sechsecks).
- **Farbsehschwäche:** vorerst nicht berücksichtigt; später eventuell ein umschaltbarer Farbsatz.

#### Gestalten mit Formen

Alles Sichtbare wird aus gefüllten Formen gebaut, die übereinander liegen (volle Form, darüber verkleinerte Formen über `shrink()`), nicht aus Linien. Linien überlappen an den Ecken nicht sauber und ragen halb über die Form hinaus. Beispiele: Rand von Spieler und Gegnern, Verlauf der Projektile, Druckwelle.

#### Formen und Kollision

- Formen: Kreis, Rechteck, Dreieck, Fünfeck, Sechseck. Dreieck, Fünfeck und Sechseck sind regelmäßig, ihre Größe ist der Abstand vom Mittelpunkt zu den Ecken. Dreieck und Fünfeck zeigen mit einer Ecke nach oben, das Sechseck mit Ecken nach links und rechts (oben und unten flach), das Rechteck steht achsenparallel.
- Die Form ist die Hitbox. Es gibt keine getrennten Hit-, Hurt- oder Pushboxen: Treffer, Wegschieben unter Gegnern und Spieler gegen Gegner benutzen dieselbe Prüfung.
- Formen drehen sich nicht. Ausnahme ist der Spieler, dessen Hitbox ein Kreis ist und deshalb von der Drehung nicht abhängt.
- `collide()` prüft jede Form gegen jede Form. Zuerst werden die Umkreise verglichen, nur bei Überlappung folgt der genaue Test nach dem Separating Axis Theorem. Das Ergebnis ist `None` oder der kürzeste Vektor, der das zweite Objekt aus dem ersten schiebt.
- `GameObject.collides_with(other)` fragt nur, ob sie sich berühren, `GameObject.get_push(other)` liefert den Schiebevektor.

#### Kampfsystem

##### Data-Driven Design

Komposition und Konfiguration statt tiefer Vererbung.

- Es gibt eine Klasse `Enemy`. Gegnertypen sind Einträge in einem Dictionary `ENEMY_DEFINITIONS` in `game/data/enemy_data.py`; der Schlüssel ist der Name des Typs. `Enemy` liest den Eintrag und baut sich daraus zusammen.
- Code braucht nur, was Verhalten hat:
    - Form: Objekt aus `shapes.py`. Der Eintrag nennt die aktive Form in `"shape"` und hat unter `"shapes"` einen eigenen Wertesatz für jede Form.
    - KI (`ai_type`): eine Klasse pro Verhaltensart in `AI_TYPES`: `chaser` (läuft auf das Ziel zu), `ranger` (bleibt knapp innerhalb der Reichweite seiner ersten Waffe stehen), `idle` (bewegt sich nicht). Alle bleiben stehen, solange eine Waffe mit `stand_while_charging` auflädt.
    - Waffen: Objekte, im Eintrag beim Namen genannt
- Alles andere sind Werte.
- Waffen folgen demselben Muster (`WEAPON_DEFINITIONS` in `game/data/weapon_data.py`). `WEAPON_DEFAULTS` listet alle Einstellungen einer Waffe mit ihrem üblichen Wert, `REQUIRED` heißt: kein üblicher Wert, jeder Eintrag muss ihn nennen. Ein Waffeneintrag nennt nur, was abweicht, in derselben Reihenfolge und unter denselben Überschriften: Gameplay (oft angepasst) zuerst, dann Identity, Look und Effects (einmal eingestellt). `Weapon` legt ihn mit `with_defaults()` (`systems/definitions.py`) auf die Standardwerte. Unbekannte Schlüssel (Tippfehler) und fehlende Pflichtschlüssel brechen sofort mit klarer Meldung ab. Dasselbe Muster gilt für alle Dateien in `data/`: Gegner (`ENEMY_DEFAULTS`, in `Enemy.__init__`), Spieler (`PLAYER_DEFAULTS`, in `Player.__init__`), Maps (`MAP_DEFAULTS`, in `run_game()`), Animationen (`ANIMATION_DEFAULTS` je Typ, in `get_preset()`) und Projektilstile (`PROJECTILE_STYLE_DEFAULTS`, in `get_style()`). Ein Angriff ist dadurch nicht an einen Träger gebunden: Spieler und Gegner tragen dieselben Waffen. Die Einträge tragen die Seite im Namen (`<seite>_<waffe>`, z. B. `player_rifle`, `enemy_rifle`, `enemy_wave`), weil sich Werte und Stil je Seite unterscheiden.
- Es gibt eine Klasse `Weapon`. Sie übernimmt Takt (Aufladen → Auslösen → Abklingzeit), Reichweite und Zielwahl und löst selbst aus, sobald ein gültiges Ziel in Reichweite ist. Die KI eines Gegners entscheidet die Bewegung und darf den Zustand seiner Waffen lesen und später steuern (z. B. stehen bleiben, solange eine Waffe mit `stand_while_charging` auflädt).
- Was die Waffe erzeugt, nennt `"projectile_type"`. Code pro Art gibt es nur bei den Projektilen (`Bullet` fliegt in seiner Richtung und dreht sich pro Frame höchstens um `projectile_turn_rate` × `dt` Grad zum Ziel, solange es lenkt (`homing`; endet nach `projectile_homing_time` Sekunden, `None` lenkt bis zum Ende), `Wave` wächst um den Träger). Beide verschwinden nach `projectile_lifetime`; `Bullet` löst sich dabei auf: In den letzten `projectile_dissolve_time` Sekunden ist es harmlos (`harmless`, die Trefferprüfung überspringt es), schrumpft und verliert nach und nach die Stücke der Voreinstellung in `projectile_expire_animation` (`None` für keine). Die Stücke behalten nur einen Teil (`inherit`) seiner Geschwindigkeit und bleiben dadurch zurück. Bei einem Treffer erzeugt `Bullet` an der Trefferstelle die Voreinstellung in `projectile_hit_animation` (Einschlag, Splitter fliegen zurück und bewegen sich mit dem Ziel mit, `carry`, damit es nicht in sie hineinläuft); tötet der Treffer das Ziel, stattdessen `projectile_kill_animation` (Splitter fliegen nach vorn durch). Ihre Werte stehen als `projectile_*` im Eintrag der Waffe.
- Mögliche Ziele sind alle Objekte in `GameObject.all_objects`, gefiltert mit `can_hit()`.
- Effekte bei Ereignissen stehen als Liste im Eintrag, z. B. `on_death` beim Gegner. Jeder Effekt ist ein Dictionary mit dem Namen in `"effect"` und seinen Werten. `EFFECTS` in `systems/effects.py` ordnet den Namen einer Funktion `(owner, values)` zu; `Enemy.die()` führt alle Effekte aus, bevor der Gegner verschwindet. Neue Effekte sind neue Funktionen, `Enemy` ändert sich dafür nicht.
- Vorhandene Effekte: `spawn` (Gegner erzeugen), `crumble` (Zerbröseln: eine `Animation` aus Brocken in Kern- und Randfarbe, die in Grüppchen auseinanderfliegen, abbremsen, optional nach oben treiben und ausblenden). Der Effekt nennt nur eine Voreinstellung aus `ANIMATION_DEFINITIONS` (`"animation": "crumble_small"`); dort stehen alle Werte, damit derselbe Stil für viele Gegner gilt. `Animation` ist allgemein gebaut und wird auch für den Zerfall von Projektilen (`bullet_decay`) und den Einschlag (`bullet_impact`, `bullet_pierce`) benutzt; Ein Teil der Stücke kann als enges Bündel in eine feste Richtung fliegen (`core_count`, `core_angle`, `core_spread`), der Rest in Grüppchen innerhalb `burst_angle`. Über `appear_delay` und `hold` können Stücke erst unsichtbar fliegen, dann aufploppen und kurz stillstehen (Standbild nur der Stücke, das Spiel läuft weiter).

Beispiel für den Aufbau eines Eintrags (Werte sind Platzhalter):

```python
ENEMY_DEFINITIONS = {
    "bit": {
        # Gameplay (required)
        "max_health": ...,
        "speed": ...,
        "ai_type": "chaser",
        "weapons": ["enemy_wave"],

        # Gameplay (changed)
        "on_death": [{"effect": "crumble", "animation": "crumble_small"}],

        # Look (required)
        "shape": "rectangle",
        "shapes": {"circle": {"radius": ...}, "rectangle": {"width": ..., "height": ...}, ...},
        "color": (...),
        "border_color": (...),
    },
}
```

`flying`, `tags`, `target_tags` und `immunities` stehen nicht im Eintrag: Der Bit übernimmt die Standardwerte aus `ENEMY_DEFAULTS` (am Boden, `{"enemy"}`, zielt auf `{"player"}`, keine Immunitäten).

##### Maps, Start und Testraum

- Welche Map gespielt wird, steht in `START_MAP` in `config.py` (`"main"` oder `"test_range"`). `run_game()` legt ihren Eintrag mit `with_defaults()` auf `MAP_DEFAULTS`.
- Einen `Spawner` gibt es nur, wenn `spawn_enemies` der Map nicht leer ist. Er erzeugt alle `spawn_interval` Sekunden einen zufälligen Gegner aus dieser Liste im Abstand `spawn_distance` vom Spieler.
- `place_enemies`: Gegner an festen Stellen, eine Liste von Dictionaries mit `enemy` (Name in `ENEMY_DEFINITIONS`), `cell` (Spalte und Zeile im Raster, gezählt von oben links) und optional `changed`. `Map.cell_center(cell)` rechnet die Zelle in die Weltposition ihrer Mitte um.
- `changed` sind Werte, die nur für diesen einen Gegner gelten. `Enemy(x, y, name, target, changed)` legt sie über den Eintrag, bevor `with_defaults()` die Standardwerte ergänzt; Tippfehler darin brechen deshalb genauso ab. Beispiel im Testraum: ein Byte mit `{"ai_type": "idle", "weapons": []}` steht still und ist unbewaffnet.
- Die Zeichen des Hintergrundrasters stehen mittig in ihren Zellen, damit platzierte Gegner und Raster zusammenpassen.

##### Tags

Jedes Objekt, das getroffen werden kann (Spieler, Gegner, Bodeneffekt), hat:

- `tags`: was das Objekt ist, z. B. `{"enemy"}`
- `flying`: Ebene, `True` (fliegend) oder `False` (am Boden), nie beides. Standard ist `False`.
- `immunities`: wogegen es immun ist, z. B. `{"melee"}`

Wer angreift, hat zusätzlich:

- `target_tags` (Träger): welche Fraktionen er treffen will, z. B. `{"player"}`. Waffen und Projektile übernehmen sie vom Träger.
- `reach` (Waffe): welche Ebenen die Waffe erreicht, z. B. `{"grounded", "flying"}` oder für Bodeneffekte `{"grounded"}`. Projektile übernehmen sie von der Waffe.
- `tags` (Waffe): die Angriffsart, z. B. `{"ranged"}`. Projektile übernehmen sie von der Waffe.

`can_hit(attacker, target)` in `systems/combat.py` erlaubt einen Treffer, wenn alle Bedingungen erfüllt sind:

1. Das Ziel ist weder der Angreifer noch sein Träger.
2. Fraktion: `target_tags` des Angreifers und `tags` des Ziels haben ein gemeinsames Element.
3. Ebene: `reach` des Angreifers enthält die Ebene des Ziels (`"flying"` oder `"grounded"`).
4. Immunität: `tags` des Angreifers und `immunities` des Ziels haben kein gemeinsames Element.

Fraktion und Ebene werden getrennt geprüft, weil der Träger entscheidet, wen er angreifen will, die Waffe aber, was sie erreicht. Waffen, Nah- wie Fernkampf, und Explosionen erreichen beide Ebenen. `flying` bedeutet nur, dass ein Objekt von Bodeneffekten nicht betroffen ist und nichts am Boden auslöst (Minen, Trittschalter, Giftpfützen); diese haben `reach` `{"grounded"}`.

Grundvokabular:

- Fraktionen: `player`, `enemy`, `hazard`, `destructible`
- Ebenen (für `reach`, nicht in `tags`): `grounded`, `flying`
- Angriffsart: `melee`, `ranged`

Zustände ändern Tags zur Laufzeit. Beispiel Verwirrung: Der Gegner bekommt `"enemy"` zusätzlich in seine `target_tags`. Beispiel Unsichtbarkeit: Das Ziel bekommt ein Tag wie `"invisible"`, das bestimmte Waffen ausschließt.

##### Trefferablauf

Erkennen, Regel und Wirkung sind getrennt:

1. **Erkennen (zentral):** `check_hits()` prüft jeden Frame alle Projektile gegen alle Objekte: Tag-Regel (`can_hit`), dann Kollision (Form gegen Form). Ziele, die im selben Frame schon gestorben sind, werden übersprungen, damit Effekte beim Tod nicht doppelt laufen.
2. **Reaktion (Angriffs-Objekt):** `on_hit(target)`: Das Angriffs-Objekt bekommt den Treffer gemeldet und entscheidet selbst, was folgt: verschwinden, weiterfliegen, sich das Ziel merken. Angriffe mit Lebensdauer (z. B. Welle) treffen jedes Ziel höchstens einmal und halten dafür eine Menge der getroffenen Ziele.
3. **Wirkung (Ziel):** Das Ziel wendet den Schaden in `take_damage(amount, source)` an. Unverwundbarkeit, Schild und später Resistenzen liegen beim Ziel.

##### Mündung, Formphase und Druckwelle

- `Weapon.muzzle(target)` liefert Mündungsposition und Schussrichtung: `muzzle_offset` Pixel vom Mittelpunkt des Trägers auf der Linie zum Ziel. Sie wird bei jedem Aufruf neu berechnet und wandert deshalb am Rand mit, wenn sich Träger oder Ziel bewegen. Projektile entstehen an der Mündung (Offset 0 = Mittelpunkt, z. B. bei der Welle).
- Formphase (`charge_animation`, Voreinstellung z. B. `bullet_gather`): Während `charge_time` blenden um die Mündung einige Stücke ein und fliegen hinein, gleichzeitig wächst dort die Kugel von 0 auf volle Größe; bei Fortschritt 1 wird abgefeuert. Beides ist nur Zeichnung in `ChargeDisplay.draw_front()`, ohne Hitbox; `Weapon` ruft beim Start des Aufladens `ChargeDisplay.start()` auf. Die Stücke speichern nur ihren Startversatz zur Mündung, Position = Mündung + Versatz × (1 − Fortschritt).
- Druckwelle (`muzzle_animation`, Voreinstellung z. B. `muzzle_blast`): `fire()` erzeugt vor dem Projektil einen `Blast`. Er fragt jeden Frame `weapon.muzzle(target)` und bleibt dadurch am Träger und auf das Ziel ausgerichtet. Das weiche Bild (Kegel mit nach innen gewölbten Seiten, `curve`) wird einmal pro Voreinstellung vorgerendert (`Blast.images`, Unschärfe über `smoothscale` klein und wieder groß), pro Frame nur gestreckt (Wachsen), in der Breite leicht schwankend (Wabern), gedreht, abgedunkelt (Ausblenden) und mit `BLEND_ADD` aufgehellt statt deckend gezeichnet.
- Schweif (`projectile_trail_animation`, Voreinstellung z. B. `bullet_trail`): Eine fliegende `Bullet` hinterlässt alle `interval` Sekunden einen `Haze` knapp hinter sich, leicht seitlich gestreut, in ihrer eigenen Farbe. Hauche, die innerhalb eines Frames fällig waren, werden dorthin gesetzt, wo die Kugel zu ihrem Zeitpunkt war; der Abstand bleibt so bei jeder Bildrate gleich. Jeder Hauch schrumpft (`grow` < 0) und blendet aus, der Schweif läuft dadurch dünn aus. Bild und Zeichnen wie bei `Blast`: einmal weichgezeichnet vorgerendert (`Haze.images`), mit `BLEND_ADD` aufgehellt. Beim Auflösen der Kugel endet der Schweif.
- Typen der Voreinstellungen: Jede Voreinstellung in `ANIMATION_DEFINITIONS` nennt in `"type"`, welcher Effekt sie zeichnen kann (`particles`: `Animation`, `blast`: `Blast`, `gather`: `ChargeDisplay.draw_gather()`, `trail`: `Haze`). Code holt Voreinstellungen nur über `get_preset(name, typ)` in `systems/presets.py`, das sie auf die Standardwerte ihres Typs in `ANIMATION_DEFAULTS` legt; Projektilstile entsprechend nur über `get_style(name)`; nennt ein Eintrag eine Voreinstellung des falschen Typs, bricht das sofort mit einer klaren Meldung ab. Eine Zuordnung Typ → Klasse wie bei `PROJECTILES` gibt es nicht, weil die Effekte unterschiedliche Argumente brauchen und nie über den Typ erzeugt werden.
- Die Druckwelle zeigt auf ihr Projektil (`Blast.follow()`), nicht auf das Ziel: Eine lenkende Kugel weicht von der Linie Träger–Ziel ab. Ist das Projektil weg, behält sie die letzte Richtung. `Weapon.muzzle_towards(point)` liefert dafür die Mündung zu einem beliebigen Punkt.

---

# Teil V – Entscheidungen

Grundsatzentscheidungen mit Begründung, in der Reihenfolge, in der sie getroffen wurden. Ersetzte Entscheidungen bleiben stehen und verweisen auf ihre Nachfolger. Ab dem 09.12.2026 trägt jede Entscheidung ihr Datum; die älteren lassen sich über die Commits von `docs/decisions.md` im Repo datieren (bis 04.12.2026).

### Python und Pygame statt C++ und OpenGL

Ursprünglich war das Spiel in C++ mit OpenGL geplant. Build-System, Speicherverwaltung und Grafik-API gleichzeitig zu lernen, bevor etwas Spielbares entsteht, war zu viel auf einmal. Mit Python und Pygame steht die Spiellogik im Vordergrund. Eine spätere Portierung nach C++ und OpenGL bleibt offen und wird entschieden, wenn die Python-Version fertig ist.

### Asteroids von Boot.dev als Ausgangspunkt

Das Asteroids-Projekt liefert bereits Spielschleife, Sprite-Groups, Kreis-Kollision und Projektile. Bit Survivors baut darauf auf, statt bei null anzufangen.

### uv für Python-Version und Abhängigkeiten

uv verwaltet Python-Version (`.python-version`), virtuelle Umgebung und Abhängigkeiten. `uv.lock` wird committet, damit auf jedem Rechner exakt dieselben Versionen installiert werden.

### Ordner nach Rolle im Spiel

Code liegt im Paket `game/`, sortiert nach Rolle: `core/` für Basisklassen ohne Spielinhalt, `entities/` für Objekte mit Position in der Welt, `weapons/` für Waffen und Projektile, `systems/` für Logik über viele Objekte. Gefragt wird bei jeder Datei, was sie im Spiel ist, nicht welcher Dateityp. Neue Unterordner entstehen erst bei Bedarf.

`[Verworfen]` _Ersetzt durch „Ordner `data/`, `objects/`, `systems/`“ (siehe unten)._

### Spiellogik in 2D-Weltkoordinaten, Darstellung getrennt

Alle Spiellogik rechnet auf einer flachen Ebene in Weltkoordinaten. Nur das Zeichnen rechnet in Bildschirmkoordinaten und entscheidet über die Optik. Ob das Spiel reines 2D bleibt oder pseudo-isometrisch mit geometrischen Formen dargestellt wird, ist damit eine reine Darstellungsfrage und kann später entschieden werden.

### Build aus Gegenständen, Stats aus Meta-Progression

Wie bei Vampire Survivors entsteht der Build während eines Runs aus gefundenen Gegenständen mit Stufen und Fusionen. Dauerhafte Stat-Verbesserungen gibt es über die Meta-Progression zwischen den Runs.

`[Verworfen]` _Ersetzt durch „Build aus Ausrüstung, Run als Prüfung“ (siehe unten)._

### Dokumentation im Repo statt GitHub-Wiki

Dokumentation liegt in `docs/` und wird zusammen mit dem Code versioniert. Ein GitHub-Wiki wäre ein separates Repository; Code- und Doku-Änderungen ließen sich nicht im selben Commit festhalten.

### Kollision: Kreise gegen achsenparallele Formen

Spieler und Projektile sind Kreise, Gegner haben eigene Formen, drehen sich aber nicht. Geprüft wird nur „Kreis gegen Form“, jede Formklasse bringt dafür eine Methode mit. Das hält die Kollision einfach und trotzdem 1:1 zur Grafik, ohne einen allgemeinen Test für beliebige Polygone zu brauchen.

`[Verworfen]` _Ersetzt durch „Jede Form gegen jede Form“ (siehe unten)._

### Gerundete Zeichenpositionen und VSync

Weltpositionen bleiben Floats, gezeichnet wird bei gerundeter Position plus gerundetem Kamera-Offset. Werden Objekte unterschiedlich auf Pixel gebracht (abgeschnitten im `Rect`, ungerundet im Polygon), zittern sie gegeneinander. VSync mit `pygame.SCALED` und ohne festes Bildratenlimit verhindert Reißen auf Monitoren mit mehr als 60 Hz.

### Build aus Ausrüstung, Run als Prüfung

Der Build entsteht zwischen den Runs aus dauerhafter Ausrüstung (Vorbild Path of Exile), nicht zufällig während eines Runs. Bei Vampire Survivors und ähnlichen Spielen lässt sich der Zufall über Rerolls und Bannen ohnehin aushebeln, und am Ende geht es nur noch ums Hochziehen von Werten. Ein Run führt durch ein Level aus kurzen Räumen mit Abzweigungen, unterwegs gefundene Beute ist erst nach dem Run nutzbar und beim Tod verloren (Extraction). Stärker wird der Spieler zwischen den Runs.

### Verkabelung für den Buildbau

Module werden auf einer Platine verkabelt, Trigger verbinden Ereignisse mit Wirkungen. Das übernimmt die Kombinationsvielfalt der Trigger-Systeme aus Path of Exile in reduziertem Umfang und passt zum Thema. Endlosschleifen sind erlaubt.

### Komposition statt Vererbung für Spieler und Charaktere

`Player` ist eine Hülle, Charaktere sind Daten, austauschbares Verhalten (Antrieb, Mobilitätsmodul, Form) läuft über das Strategy-Muster. Charaktere unterscheiden sich überwiegend in Werten, nicht im Verhalten. Unterklassen pro Charakter würden gleiche Methoden wiederholen, und Kombinationen (z. B. Ketten mit Enterhaken) ließen sich über Vererbung nicht abbilden.

### Waffen hinter einer gemeinsamen Schnittstelle

Der Besitzer hält eine Liste von Waffen und ruft bei jeder dieselbe Methode auf. Neue Waffentypen ändern dadurch weder `Player` noch den Game Loop. Die Zielauswahl sortiert die Gegner in Reichweite, damit zusätzliche Projektile weitere Ziele treffen statt zweimal dasselbe.

### Grundwerte und Modifikatoren

Konstanten sind Grundwerte und bleiben unverändert. Endwerte entstehen aus Grundwert und Modifikatoren aus Ausrüstung, Modulschaden und Meta-Progression. Damit der spätere Umbau auf eine Stelle beschränkt bleibt, werden Grundwerte schon jetzt nur in `__init__` gelesen.

### Event Bus mit Warteschlange

Ereignisse laufen über einen zentralen Event Bus, Trigger melden sich dort an. Ausgelöste Ereignisse werden erst im nächsten Frame verarbeitet. Trigger-Schleifen führen dadurch nicht zu unendlicher Rekursion, sondern feuern einmal pro Frame und lassen sich über Abklingzeiten begrenzen.

`[Präzisiert]` _Siehe „Event Bus: Regeln direkt, Reaktionen über den Bus“ (09.12.2026): abgearbeitet im selben Logikschritt, nur neu entstehende Ereignisse in der nächsten Runde; Abklingzeiten in Sekunden._

### Angekündigte Angriffe statt Kontaktschaden

Gegner verursachen standardmäßig keinen Kontaktschaden, sondern greifen mit angekündigten Angriffen an. Jeder Treffer soll spürbar sein (keine Regeneration, Modulschaden). Das funktioniert nur, wenn Treffer vermeidbar sind. Kontaktschaden bleibt als Eigenschaft einzelner Gegnertypen erhalten.

### Fortschrittsleiste statt Erfahrungspunkte im Run

Ohne Machtzuwachs im Run haben Erfahrungspunkte im Run keine Funktion. Die Leiste zeigt stattdessen den Fortschritt der Map (Kills, Zeit) und gibt bei 100 % den Ausgang frei. Das betrifft nur das Aufleveln im Run; ein Spielerlevel über die Runs hinweg gibt es (siehe „Spielerlevel als Zugriffsebene“).

### Keine Energie für die Bewegung im Level

Geplant war eine Energie, die das Freischalten neuer Räume kostet und gerade für den direkten Weg zum Boss reicht. Das Erkunden hat aber schon einen Preis: Lebenspunkte regenerieren nicht, und jeder zusätzliche Kampfraum kann Lebenspunkte und Module kosten. Die Energie hätte außerdem ein eigenes Run-Ende bei leerer Energie gebraucht, samt Regeln gegen absichtliches Verhungern als Farmstrategie. Stattdessen ist der Hauptweg immer offen, und optionale Räume werden mit Schlüsselkarten geöffnet. Ob das Level als Knotenkarte oder als Räume mit Türen dargestellt wird, ist davon unabhängig.

### Formen als Komposition

Gegner erben nicht von einer Formklasse, sondern halten ihre Form als Objekt (`self.shape`). Würde `Enemy` von einer Rechteckklasse erben, wäre jeder Gegner ein Rechteck; Kreise, Sechsecke oder Formen mit weggebrochenen Ecken ließen sich nur über Mehrfachvererbung abbilden, deren `__init__`-Verkettung fehleranfällig ist. Formen kennen keine Position und bekommen sie beim Aufruf übergeben.

### Spieler: Sechseck mit Inkreis als Hitbox

Der Spieler wird als Sechseck gezeichnet. Die Form ist gleichmäßig, hat gerade Kanten und eine Spitze, die die Blickrichtung zeigt, und passt zu jedem Antrieb. Die Hitbox ist der Inkreis: Er dreht sich nicht mit, ist kleiner als die Grafik und fühlt sich deshalb fair an. Die Hitbox ist unabhängig von Skin und Antrieb, damit die Optik keinen spielerischen Vorteil bringt. Gegner bekommen dagegen exakte Hitboxen.

### Optik: glatter Spieler in einer pixeligen Welt

Der Spieler wird geglättet gezeichnet, Gegner und Welt bleiben pixelig. Das ist Teil des Themas: Der Spieler ist ein modernes Programm, das in ein altes, verfallenes Netz eindringt (ähnlich dem alten Netz hinter der Blackwall in Cyberpunk). Der Kontrast macht den Spieler zudem jederzeit gut erkennbar.

`[Verworfen]` _Ersetzt durch „Alles geglättet“ (siehe unten)._

### Lebensanzeige im Sechseck des Spielers

Die Lebenspunkte werden im Sechseck des Spielers angezeigt statt in einer Leiste, die mitschwebt. Weil der Spieler in jede Richtung schauen und fahren kann, gibt es um ihn herum keine Stelle, an der eine schwebende Leiste nicht irgendwann im Weg wäre. Die Anzeige besteht aus fünf Segmenten: vier Segmenten an den grauen Kanten und einem Kreis in der Mitte, der als letztes verloren geht. Die Segmente halten zum Rand des Spielers, zueinander und zum Kreis denselben Abstand und sind innen rund um den Kreis ausgeschnitten. Sie richten sich nach dem Anteil `health / max_health` und nicht nach festen Lebenspunkten, damit die Anzeige auch dann stimmt, wenn Modifikatoren den Höchstwert verändern. Ein Segment geht erst verloren, wenn seine Lebenspunkte vollständig weg sind (Aufrunden). Leere Segmente haben eine dunklere Fläche als der Körper und einen Rand, der dunkler ist als der des Spielers; sie wirken dadurch wie leere Fächer. Die Segmente geben dem Sechseck außerdem Struktur und lassen sich später für Schild und Zustände nutzen.

### Spieler aus gefüllten Flächen statt dicker Linien

Pygame zeichnet dicke Linien als einzelne Rechtecke, die an Ecken nicht sauber aufeinandertreffen. Ränder entstehen deshalb aus zwei gefüllten Flächen: die Form voll in der Randfarbe, darüber dieselbe Form um die Linienbreite eingerückt in der Flächenfarbe. Sprites wurden verworfen: Der Spieler dreht sich stufenlos, ein gedrehtes Bild wird neu abgetastet und verliert die Schärfe, die das Supersampling bringt, und jede Kombination aus vollen und leeren Segmenten bräuchte eigene Ebenen. Radius 20 war für die Segmente zu klein, 40 zu groß, 30 ist der aktuelle Wert.

### Eingelassener Bügel statt schwebender Richtungsanzeige

Ein orangefarbener Bügel auf dem Rand und eine schwebende Anzeige davor waren zu aufdringlich; helle, blaue und bronzefarbene Bügel passten nicht. Stattdessen ist der Bügel als dunkle Aussparung in den Rand eingelassen, darin sitzt eine schmale orangefarbene Leiste. Orange kommt damit nur noch an einer Stelle vor und zeigt die Blickrichtung. Die Enden von Bügel und Leiste zeigen verlängert auf die Mitte des Sechsecks.

### Datengetriebene Gegner, Waffen, Spieler und Maps

Es gibt keine Klasse pro Gegnertyp oder Waffe. Gegner, Waffen, Spieler und Maps sind Einträge in Dictionaries in `game/data/`, und je eine Klasse baut sich daraus. Code gibt es nur für Verhalten: Formen, KI-Arten und Projektilarten. Gegnertypen unterscheiden sich überwiegend in Werten; eine Klasse pro Typ würde dieselben Methoden wiederholen. Waffen sind dadurch nicht an einen Träger gebunden, Spieler und Gegner nutzen dieselbe Klasse. Neue Inhalte sind neue Einträge, keine neuen Klassen.

### Trefferregel über Tags

Ob ein Angriff ein Ziel trifft, entscheidet eine zentrale Regel über Mengen von Tags statt über Typprüfungen: Fraktion (`target_tags` gegen `tags`), Ebene (`reach` gegen `flying`) und Immunität (Angriffsart gegen `immunities`). Neue Fraktionen, Zustände wie Verwirrung oder Immunitäten ändern nur Tags, nicht den Code der Trefferprüfung. Erkennen (zentral), Reaktion (Projektil) und Wirkung (Ziel) sind getrennt.

### Jede Form gegen jede Form

Die Kollision prüft jede Form gegen jede Form: Umkreise als schneller Vortest, danach das Separating Axis Theorem für konvexe Formen. Das Ergebnis ist zugleich der Schiebevektor. Damit gibt es keine getrennten Hit-, Hurt- und Pushboxen mehr, und Projektile müssen keine Kreise sein (z. B. die Welle als Rechteck oder Sechseck). Formen drehen sich weiterhin nicht, mit Ausnahme des Spielers, dessen Hitbox ein Kreis ist.

### Ordner `data/`, `objects/`, `systems/`

Seit Gegner und Waffen Daten sind, trägt die Sortierung nach Rolle nicht mehr: Es gibt nur noch eine Gegner- und eine Waffenklasse. Der Code ist deshalb in drei Ordner ohne Unterordner geteilt: `data/` für Definitionen, `objects/` für alles, wovon es Instanzen im Spiel gibt, `systems/` für alles andere.

### Abwärtsspirale gewollt, Vorbereitung statt Ausgleich

Fehler und Pech im Run wirken bis zum Ende des Runs nach: Lebenspunkte regenerieren nicht, beschädigte Module bleiben schwächer, und das Spiel gleicht nichts aus. Ein Run ist eine Expedition, auf die man sich vorbereitet; wer schlecht vorbereitet ist oder schlecht spielt, trägt die Folgen. Das Gegengewicht ist Information vorab: Das Gebiet und was dort allgemein zu erwarten ist, sind bekannt, die genauen Räume nicht. Zufall darf einen Run in Ausnahmefällen unfair machen, gute Vorbereitung muss ihn aber merklich beherrschbarer machen.

### Waffen autonom, Spieler steuert Bewegung und aktive Fähigkeiten

Waffen sind selbst programmierte, eigenständige Waffensysteme und kämpfen automatisch. Der Spieler trägt genau zwei davon, ohne feste Rollen. Er selbst steuert die Bewegung und löst aktive Fähigkeiten aus, etwa Ausweichen, Hacken, Kontrolleffekte und Parieren. Damit bleibt der Kampf überschaubar, und der Spieler hat trotzdem Einfluss über mehr als nur die Bewegung.

### Spielerlevel als Zugriffsebene

Leisten zu füllen motiviert, deshalb gibt es ein Spielerlevel über alle Runs hinweg. Damit es die Vorbereitung nicht ersetzt, schaltet es nur frei: Gebiete in Bereichen von 5 Leveln und Module mit Voraussetzungen bis etwa Level 50. Erfahrung gibt es nur im Gebiet des eigenen Bereichs, Grinden in niedrigeren Gebieten bringt nichts. Beim Tod geht Erfahrung bis zum letzten Checkpoint verloren, Checkpoints liegen an den Bereichsgrenzen. Die letzten Level bis 99 oder 100 dauern sehr lange und zeigen vor allem die Spielzeit. Im Setting ist das Level die Zugriffsebene des Hackers; eine mitlernende KI als Begründung wurde nicht gewählt.

### Roguelike-Extraction statt Survivors-like

Das Projekt begann als Survivors-like. Mit Builds aus Ausrüstung, Runs durch ein Level aus Räumen und Extraction ist es inzwischen ein Roguelike mit Extraction. Vom Survivors-like bleiben die automatisch feuernden Waffen und Gegnermassen als eine Raumvariante unter vielen. Der Name Bit Survivors bleibt.

### Drehrate statt getrennter Bahnen für gerade und verfolgende Projektile

_Entschieden: 06.12.2026_

Fliegende Projektile haben eine eigene Flugrichtung und drehen sich höchstens um `projectile_turn_rate` × `dt` zum Ziel, zusätzlich zeitlich begrenzt über `projectile_homing_time`. Gerade (0), verfolgend (hoch) und raketenartig (dazwischen) sind damit Werte desselben Verhaltens statt eigener Klassen. Ob ein Projektil ausweichbar ist, ergibt sich aus Drehrate, Lenkzeit und Geschwindigkeit. Projektile verschwinden bei Kollision oder am Ende ihrer Lebensdauer, nicht am Zielpunkt.

### Byte: Fünfeck, angekündigter Fernschuss

_Entschieden: 06.12.2026 (Byte als Fernkämpfer), 09.12.2026 (Fünfeck endgültig, Werte vorläufig)_

Das Byte ist ein Fünfeck und Fernkämpfer. Sein Schuss ist angekündigt (Aufladen mit Ziellinie, die von Gelb nach Rot wechselt) und lenkt nur kurz, damit er ausweichbar bleibt. Die aktuellen Werte (Drehrate 60 °/s, Lenkzeit 0,5 s) sind vorläufig; das Balancing kommt später.

### Effekte beim Tod als Liste von Funktionen

_Entschieden: 06.12.2026_

Was beim Tod eines Gegners passiert, steht als Liste `on_death` im Eintrag. Jeder Effekt ist eine Funktion `(owner, values)`, `EFFECTS` ordnet den Namen zu. Neue Effekte sind neue Funktionen, `Enemy` ändert sich dafür nicht. Auch die Todesanimation ist ein solcher Effekt (`crumble`), damit sie pro Gegner wählbar ist.

### Trefferblitz als Farbtausch

_Entschieden: 06.12.2026, bestätigt 09.12.2026_

Ein getroffener Gegner tauscht für einen Moment die Farben von Rand und Kern. Weißes Überzeichnen wurde dafür verworfen. Voraussetzung ist die Farbregel: Der Rand ist deutlich heller als der Kern, sonst ist der Tausch kaum zu sehen. `invert` und `fixed` bleiben als Modi wählbar.

### Farbkonzept: warm gegen kühl

_Entschieden: 07.12.2026_

Freund und Feind unterscheiden sich über warme und kühle Farben: Angriffe von Gegnern warm, Angriffe des Spielers kühl. Pro Seite gibt es einen Projektilstil, Waffen nennen ihn statt eigener Farben. Projektile unterscheiden sich sonst über Form und Verhalten. Die verbindlichen Werte stehen in `docs/architecture.md`, „Farbkonzept“.

### Effektbudget

_Entschieden: 07.12.2026_

Effekte haben eine Rangfolge nach Spielrelevanz: angekündigte Angriffe und Treffer am Spieler oben, Treffer an Gegnern darunter, Kosmetik unten. Je weiter unten, desto dezenter. Viele einzeln gute Effekte ergeben zusammen sonst nur Matsch.

### Alles aus gefüllten Formen

_Entschieden: 07.12.2026_

Die Regel aus „Spieler aus gefüllten Flächen statt dicker Linien“ gilt für alles Sichtbare: Ränder, Verläufe, Druckwellen und Ziellinien entstehen aus übereinanderliegenden gefüllten Formen (`shrink()`), nicht aus Linien.

### Alles geglättet

_Entschieden: 09.12.2026 (geglättete Gegner seit 06.12.2026)_

Spieler, Gegner und Projektile werden geglättet gezeichnet; nur das Hintergrundraster bleibt pixelgenau. Der Spieler hebt sich über Form, Farbe und die orange Akzentfarbe ab, nicht über einen Wechsel des Zeichenstils. Der Pixelmodus für Gegner bleibt im Code erhalten, falls er für einen Effekt gebraucht wird. Ersetzt „Optik: glatter Spieler in einer pixeligen Welt“.

### Namen mit der Seite vorn, Datendateien `*_data.py`

_Entschieden: 08.12.2026_

Waffen und Projektilstile heißen `<seite>_<name>` (`player_rifle`, `enemy_rifle`, `enemy_wave`, `player_orb`, `enemy_orb`), weil sich Werte und Stil je Seite unterscheiden. Die Dateien in `data/` heißen `<ding>_data.py`, damit sie sich von den Klassendateien in `objects/` unterscheiden.

### Kommentare über dem Code, nicht dahinter

_Entschieden: 08.12.2026_

Kommentare im Code stehen auf Englisch als eigene Zeilen oder Überschriften über dem Code, nie hinter einer Codezeile. Dateien mit mehreren Bereichen bekommen Kapitelüberschriften, die Schlüssel der Datendateien werden einmal im Dateikopf erklärt. Grund: Kommentare hinter Codezeilen machen die Zeilen lang und unübersichtlich und lassen sich schlecht pflegen.

### Standardwerte für alle Einträge

_Entschieden: 08.12.2026_

Jede Datei in `data/` hat ein `*_DEFAULTS` mit allen Einstellungen und ihrem üblichen Wert; `REQUIRED` heißt, jeder Eintrag muss den Wert nennen. Einträge nennen nur Pflichtwerte und Abweichungen, gruppiert nach Gameplay, Identity, Look und Effects. `with_defaults()` meldet unbekannte (Tippfehler) und fehlende Schlüssel sofort beim Start. Neue Einträge bleiben dadurch kurz, und alle möglichen Einstellungen stehen an einer Stelle.

### Rauchtest nach jedem Umbau

_Entschieden: 08.12.2026_

`tests/smoke_test.py` lässt das Spiel ohne Fenster eine Minute Spielzeit laufen und schlägt bei einem Absturz fehl. Er findet, was beim Laufen abstürzt (falsche Namen, fehlende Imports, fehlende Schlüssel), nicht, ob etwas falsch aussieht. Er läuft nach jedem Umbau.

### Allgemeine Struktur ab dem ersten Fall

_Entschieden: 04.12.2026_

Was absehbar mehrfach gebraucht wird (Gegner, Waffen, Angriffe), bekommt sofort eine allgemeine Struktur, nicht erst beim zweiten Fall. Grund: Gegner, Waffen und Angriffe kommen sicher in vielen Varianten; ein Sonderfall, der später verallgemeinert werden muss, kostet doppelt. Steht als Grundsatz auch in `docs/ROADMAP.md`. Ergänzt „Eine Strategy-Klasse wird erst eingeführt, wenn es die zweite Variante gibt“ (Abschnitt 27), das für Verhalten gilt, dessen Varianten noch nicht absehbar sind.

### Backlog außerhalb des Repos

_Entschieden: 09.12.2026_

Die Roadmap im Repo enthält nur, was aktuell geplant ist. Alles Spätere steht im Backlog dieses Dokuments (Teil VIII). Grund: Viel Planung für die Zukunft im Arbeitskontext lenkt beim Arbeiten mit KI vom aktuellen Schritt ab. Aus demselben Grund liegt dieses Dokument außerhalb des Repos und wird nur hereingegeben, wenn es gebraucht wird.

`[Präzisiert]` _Seit 11.12.2026 liegt das Dokument im Repo, siehe „Gesamtdokumentation im Repo“. Die Trennung zwischen Roadmap und Backlog gilt weiter._

### Fester Zeitschritt mit Interpolation

_Entschieden: 09.12.2026_

Die Spiellogik läuft in festen Schritten (120 pro Sekunde), getrennt von der Bildrate; gezeichnet wird interpoliert. Mit variabler `dt` hing das Verhalten von der Bildrate ab: Timer verloren unterschiedlich große Reste, Ketten aus Triggern wären auf einem 144-Hz-Monitor mehr als doppelt so schnell gelaufen wie auf einem mit 60 Hz, schnelle Kugeln tunneln eher. Werte stehen in Sekunden, damit der Takt änderbar bleibt (Gegenbeispiel Factorio). Wiederholbarkeit (Replays, Tests) ist Ziel. Einzelheiten in Abschnitt 27, „Spielschleife und Zeit“.

### Event Bus: Regeln direkt, Reaktionen über den Bus

_Entschieden: 09.12.2026_

Der Bus meldet, was passiert ist; er entscheidet nichts. Regeln (Schaden, Tod, Auffüllen, Parieren) bleiben in genau einer Methode, Reaktionen (Sound, Statistik, Kampflog, Fortschritt) und Trigger melden sich beim Bus an. Die Warteschlange wird einmal pro Logikschritt an fester Stelle abgearbeitet, neu entstehende Ereignisse kommen in die nächste Runde, Trigger haben Abklingzeiten in Sekunden. Grund: Würde der Tod erst aus dem Bus entschieden, wäre ein Gegner einen Schritt lang tot und trotzdem im Spiel. Präzisiert „Event Bus mit Warteschlange“ (verarbeitet wird im selben Schritt, nicht erst im nächsten Frame).

### Nichts geht verloren: Archiv und Änderungsprotokoll

_Entschieden: 09.12.2026_

Die Gesamtdokumentation ist auch die Historie des Projekts. Beim Zusammenführen der Konzeptdateien und beim Pflegen der Roadmap sind Ideen ersatzlos verschwunden; einige wurden am 09.12.2026 aus der Git-Historie geborgen (Teil VII, B). Deshalb wird nichts mehr gelöscht: Ersetztes und Entferntes kommt wörtlich ins Archiv, jede Überarbeitung ins Änderungsprotokoll, und jede neue Fassung wird maschinell gegen die vorige geprüft. Regeln am Anfang des Dokuments.

### Gesamtdokumentation außerhalb des Repos

_Entschieden: 09.12.2026 (Konzeptdateien seit 04.12.2026 nicht mehr im Repo)_

Ideen, Pläne und Entscheidungen stehen in dieser Gesamtdokumentation außerhalb des Repos. Im Repo stehen nur der Ist-Zustand (`docs/architecture.md`), die Arbeitsliste (`docs/ROADMAP.md`) und die README. So wird Geplantes oder Verworfenes beim Arbeiten am Code nicht mit dem verwechselt, was tatsächlich umgesetzt ist. „Dokumentation im Repo statt GitHub-Wiki“ gilt weiter für die Doku des Codes.

`[Verworfen]` _Ersetzt durch „Gesamtdokumentation im Repo“ (siehe unten)._

### Event Queue: Meldung aus Typ und Dictionary

_Entschieden: 10.12.2026_

Eine Meldung ist ein Tupel aus Typ (String) und Daten (Dictionary), keine Klasse mit Attributen. Nur der Typ ist bei allen Meldungen gleich, das Dictionary nimmt beliebig viele Werte auf; eine Funktion `add_event(event_type, data)` reicht dadurch für jede Art von Meldung. Muster: Event Queue nach Nystrom in der Broadcast-Variante. Einzelheiten in Abschnitt 27, „Umsetzung“.

### Funktionen heißen nach dem, was sie tun

_Entschieden: 10.12.2026_

Ein Name sagt, was die Funktion tut und womit sie arbeitet: `add_event`, `add_subscriber`, `call_subscribers`. Übliche Namen aus Mustern (`emit`, `publish`, `notify`, `send`, `process`) werden nicht übernommen, wenn sie nicht beschreiben, was passiert. Die Roadmap ist eine Arbeitsliste: Auch Namen, die dort stehen, werden geprüft, bevor sie in den Code kommen.

### Alles erfassen, die Zuhörer entscheiden über die Anzeige

_Entschieden: 10.12.2026_

Jedes Ereignis im Spiel landet in der Warteschlange, auch abgewehrte oder ignorierte Treffer und Treffer an Deko-Objekten. Was sichtbar wird, entscheiden die Zuhörer; ein Kampflog im Spiel kann Deko-Treffer ausblenden. Laufende Zustände (Bewegung, Zielen) nur hinter einem Schalter in `config.py`, reine Optik gar nicht. Grund: Alle Abläufe sollen nachvollziehbar sein, für spätere Statistiken, Trigger und zum Debuggen.

`[Präzisiert]` _Siehe „Laufende Zustände nicht melden, Replays über Eingaben“ (10.12.2026): Der Schalter für laufende Zustände entfällt._

### Das Spiel ist vollständig Englisch

_Entschieden: 10.12.2026_

Code, Namen, Kommentare, Event-Typen und Keys, Ausgaben im Terminal, Kampflog und alle Texte im Spiel sind Englisch. Deutsch sind nur die Dokumentation (`docs/`, README, dieses Dokument) und die Arbeit am Projekt. Erweitert „Kommentare über dem Code, nicht dahinter“ (08.12.2026), wo bisher nur Kommentare als englisch festgelegt waren.

### Kampfregeln als Funktionen über Attribute, Mittelweg statt ECS

_Entschieden: 10.12.2026 (umgesetzt wird es nach dem Event-System)_ _Umgesetzt: 10.12.2026_

Schaden, Heilung, Unsterblichkeit, Unverwundbarkeit und Tod werden Funktionen in `systems/combat.py`, die über Attribute arbeiten, statt Methoden in jeder Klasse. Objekte halten Daten und Aussehen, Systeme die Regeln. Verworfen sind eine gemeinsame Elternklasse (Vererbung bleibt flach), eine Komponente `Health` (mehr Umbau, passt weniger zum Bestehenden) und ein vollständiges Entity Component System (Pygame ist objektorientiert gebaut, der Speichervorteil fällt in Python weg). Grund: Dieselbe Regel stand schon zweimal im Code und lief auseinander; jede weitere Klasse, die Schaden nehmen kann, wäre eine weitere Kopie. Präzisiert „Event Bus: Regeln direkt, Reaktionen über den Bus“ (09.12.2026): Die Regeln stehen weiter an genau einer Stelle, künftig als Funktion statt als Methode je Klasse. Einzelheiten in Abschnitt 27, „Objekte, Systeme und Kampfregeln“.

### KI steuert Gegner ganz, Waffen des Spielers bleiben autonom

_Entschieden: 10.12.2026_

Beim Spieler arbeiten die Waffen selbstständig, solange sie eingeschaltet sind; ein Schalter zum Ein- und Ausschalten kommt dazu. Seine Steuerung beschränkt sich auf Bewegung und Interaktion, nie auf Schaden. Bei Gegnern bestimmt die KI das ganze Verhalten, auch ob, wann und wen sie angreifen. Präzisiert „Waffen autonom, Spieler steuert Bewegung und aktive Fähigkeiten“: Das gilt für den Spieler, nicht für Gegner.

_Waffenschalter umgesetzt: 10.12.2026 (Taste E)._

### Laufende Zustände nicht melden, Replays über Eingaben

_Entschieden: 10.12.2026_

Position, Zielen, Alter und Timer, die in jedem Logikschritt neu berechnet werden, erzeugen keine Meldung, auch nicht hinter einem Schalter. Keine Reaktion (Sound, Statistik, Trigger, Kampflog) hängt an ihnen, und es wären 120 Meldungen pro Sekunde und Objekt. Nachvollziehbar werden Abläufe über aufgezeichnete Eingaben bei festem Zeitschritt und festem `LOGIC_SEED`, wie Replays seit jeher arbeiten. Gemeldet werden die einmaligen Ereignisse darum herum (Ziel gewählt, Bereich betreten, Dash, Rückstoß). Präzisiert „Alles erfassen, die Zuhörer entscheiden über die Anzeige“.

### Jeder Treffer zählt

_Entschieden: 10.12.2026_

Es gibt keine Unverwundbarkeit nach einem Treffer, weder beim Spieler noch bei Gegnern. Wer fünfmal getroffen wird, nimmt fünfmal Schaden (Vorbild Dark Souls, wo Unverwundbarkeit nur in bestimmten Zuständen gilt). Ein gezielter Zustand, in dem ein Objekt kurz keinen Schaden nehmen kann, bleibt möglich, wenn ihn eine Mechanik braucht.

### Tastenbelegung über Aktionen

_Entschieden: 10.12.2026 (geplant)_

Eingaben laufen nach dem Command-Muster: Tasten werden in `data/input_data.py` benannten Aktionen zugeordnet, `systems/input.py` übersetzt die Eingabe, ausgeführt wird über ein Dictionary Aktion → Funktion. Nur `input.py` kennt Tasten. Grund: eine Stelle für Replays, Controller und Umbelegen. Einzelheiten in Abschnitt 27, „Eingabe über Aktionen“.

### Gesamtdokumentation im Repo

_Entschieden: 11.12.2026_

Die Gesamtdokumentation liegt als `docs/game_documentation.md` im Repo und wird mit committet; die Fassung in Obsidian ist nicht mehr maßgeblich. Claude liest sie nur auf ausdrückliche Bitte oder beim Tagesabschluss, und dann nur die betroffenen Stellen; beim Tagesabschluss pflegt Claude sie. Grund: Claude arbeitet lokal im Repo; eine zweite maßgebliche Fassung außerhalb würde auseinanderlaufen. Geplantes bleibt trotzdem aus dem Arbeitskontext, weil das Dokument nicht von selbst gelesen wird. Ersetzt „Gesamtdokumentation außerhalb des Repos“.

---

# Teil VI – Ideenspeicher aus dem frühen Entwurf

Dieser Teil sammelt Ideen aus einem frühen Entwurf, der noch vom reinen Survivors-like mit Horden und Extraktionszonen ausging. Was davon ins aktuelle Konzept übernommen wurde (Tags, datengetriebene Gegner, Trigger-Bausteine, Hitscan-Laser, Aura, Splittergeschoss), steht in den Teilen I bis IV. Hier bleibt nur, was nicht übernommen ist oder dem heutigen Konzept widerspricht. Die Abweichungen sind jeweils genannt. Was dem Konzept widerspricht, ist `[Verworfen]`, alles andere `[Idee]`.

### Gegner

- `[Verworfen]` **Bit als Schwarm:** kleiner Kreis, formiert sich in Gruppen, steuert linear auf den Spieler zu, gefährlich durch Umzingelung und Kontaktschaden. _Abweichung:_ Heute ist das Bit ein Quadrat mit angekündigter Welle, Kontaktschaden ist nicht der Standard.
- `[Verworfen]` **Byte als Brocken:** große, langsame Masse (Quadrat oder Sechseck) mit vielen Lebenspunkten, fängt Projektile ab und schützt kleinere Bits dahinter, verursacht Ramm- und Kontaktschaden. _Abweichung:_ Heute ist das Byte ein Fernkämpfer. Die Rolle „Blocker, der andere Gegner deckt“ passt aber zu den Zusammenstellungen.
- `[Idee]` **Pulse:** Dreieck, fliegend, mittlere Geschwindigkeit. Hält Mindestabstand, richtet sich auf den Spieler aus und feuert nach sichtbarem Aufladen Projektile oder kurze Laserimpulse.
- `[Idee]` **Wellen-Emitter:** Zylinder- oder Ringform, bewegt sich träge oder ankert sich fest. Erzeugt regelmäßig wachsende Schockwellenringe, die den Spieler zwingen, seine Position aufzugeben oder durch Lücken zu fahren.
- `[Idee]` **Anomalie:** unberechenbare Bewegung (kurze Teleports, Haken), hinterlässt vorübergehende Gefahrenzonen am Boden. Nah verwandt mit Glitch und Speicherleck.
- `[Idee]` **Sektor-Wächter (Boss):** großes Vektorkonstrukt mit mehreren Trefferzonen und drei Phasen: Geschosssalven, dann Bit-Schwärme mit Schockwellen, dann aggressiver Nahkampf mit Ansturm.

### Waffen und Verkabelung

- `[Idee]` Wellenangriff mit eigenen Werten für Startradius, Wachstumsgeschwindigkeit, Endradius und Rückstoß; schiebt Einheiten mit geringer Masse zurück. Dafür bräuchten Objekte eine Masse.
- `[Idee]` Unterstützung „Weiterspringen“ als allgemeiner Modifikator, nicht nur als eigener Kettenblitz.
- `[Verworfen]` Auslöser „manuelle Eingabe“. _Abweichung:_ Der Kampf ist automatisch, aktive Auslösung ist eine offene Frage (Abschnitt 8).

### Spielablauf

- `[Idee]` **Sektoren:** offene Vektor-Arenen mit zufällig platzierten Barrieren oder neutralen Asteroiden als Umweltgefahr (`hazard`).
- `[Verworfen]` **Drops:** Besiegte Gegner hinterlassen Bits als Währung für Upgrades und vorübergehende Datenträger mit Bauplänen. _Abweichung:_ Heute gibt es nur Währung im Run und Ausrüstung als Beute, keine Upgrades im Run.
- `[Verworfen]` **Evakuierung:** Eine Extraktionszone erscheint nach einer Zeit oder einer Menge gesammelter Bits. Der Spieler muss sich darin halten, während die Gegnerdichte ihr Maximum erreicht. _Abweichung:_ Heute endet ein Run am Boss, am Nebenausgang oder per Tresor. Als Raumtyp mit eigener Siegbedingung („Zone halten“) wäre die Idee weiter nutzbar.
- `[Verworfen]` **Steigende Dichte:** Dichte und Stärke der Wellen steigen mit der Zeit stark an. _Abweichung:_ Heute gilt das nur für Überlebensräume.
- `[Idee]` **Grafikstil:** Vektorgeometrie im Retro-Stil im Kontrast zu detaillierten Pixel-Partikeln und Effekten.

---

# Teil VII – Archiv

Hier steht alles, was aus dem Haupttext entfernt oder ersetzt wurde, im Wortlaut. Neue Einträge kommen unten dazu, nichts wird hier gelöscht. Regeln am Anfang des Dokuments.

## A. Archivierte Fassungen

Alte Fassungen aus diesem Dokument. Nummern fortlaufend, nie neu vergeben.

### A-001 – 09.12.2026 – Kopf und Inhaltsangabe

- **Herkunft:** Kopf, Inhalt
- **Grund:** Das Dokument liegt außerhalb des Repos, Teil IV ist neu gegliedert.

```text
Dieses Dokument ist die Sammlung aller Ideen, Pläne und Entscheidungen. Maßgeblich für den Code ist `docs/architecture.md` im Repo, die Reihenfolge der Umsetzung steht in `docs/ROADMAP.md`.

- **Teil IV – Technik:** 25 Projektstruktur · 26 Spielschleife · 27 Sprite-Groups · 28 Koordinaten und Darstellung · 29 Formen und Kollision · 30 Kampfsystem · 31 Geplante Architektur · 32 Klassendiagramme
```

### A-002 – 09.12.2026 – Grundgegner Bit und Byte

- **Herkunft:** Abschnitt 9, Grundgegner
- **Grund:** Byte umgesetzt; Fünfeck entschieden statt liegendem Rechteck; Kugel lenkt kurz statt Drehrate 0 (Werte vorläufig); Waffennamen mit der Seite vorn.

```text
- `[Umgesetzt]` **Bit:** kleines Quadrat, Nahkämpfer. Läuft auf den Spieler zu, lädt sich in dessen Nähe sichtbar auf und sendet eine kleine Welle um sich aus. Wer in der Welle steht, wird getroffen. Danach folgt eine Abklingzeit, das Bit verfolgt den Spieler weiter und greift erneut an, bis es zerstört wird. Umgesetzt als Eintrag `"bit"` in `ENEMY_DEFINITIONS` mit KI `chaser` und Waffe `wave`.
- `[Geplant]` **Byte:** liegendes Rechteck, Fernkämpfer. Hält Abstand und schießt auf den Spieler. Seine Waffe ist ein eigener Eintrag in `WEAPON_DEFINITIONS`, eine Variante der Rifle mit Drehrate 0 und Aufladezeit, damit der Schuss angekündigt und ausweichbar ist; die Rifle des Spielers bleibt unverändert. Beim Tod zerbricht es (Effekt beim Tod, siehe unten). Die intakt gebliebenen Bits (Standard 1–3, zufällig, mit Modifikatoren bis zu 8) erscheinen an seiner Position.
    - Erster Schritt `[Geplant]`: Die Bits erscheinen leicht versetzt und verfolgen sofort.
    - Später `[Idee]`: Die Bits werden in zufällige Richtungen weggeschleudert, wackeln kurz und verhalten sich danach wie normale Bits. Zustände: weggeschleudert → wackeln → verfolgen. Das ist ein Startzustand der KI.
```

### A-003 – 09.12.2026 – Effekte beim Tod

- **Herkunft:** Abschnitt 9
- **Grund:** Umgesetzt, als Funktionen statt Klassen; dritte Effektart `crumble` (Todesanimation).

```text
### Effekte beim Tod `[Geplant]`

- Jeder Gegner kann beim Tod etwas auslösen. Das ist eine allgemeine Eigenschaft aller Gegner, keine Sonderregel einzelner Typen.
- Im Gegnereintrag steht `on_death`: eine Liste von Effekten, jeder mit einem Typ und seinen Werten. Ein Gegner ohne Effekte hat eine leere Liste.
- Code gibt es nur pro Effektart: je eine kleine Klasse, ein Dictionary ordnet Typ und Klasse zu (dasselbe Muster wie `AI_TYPES` und `PROJECTILES`).
- Ausgeführt wird die Liste in `Enemy.die()`. Deshalb läuft der Tod schon heute über diese eine Methode.
- Es braucht nur zwei Effektarten:
    - **Gegner erzeugen** `[Geplant]`: Gegnerart und Anzahl, auch zufällig. Erster Fall: Das Byte erzeugt 1–3 Bits.
    - **Waffe einmal feuern** `[Idee]`: löst beim Tod einmal eine Waffe aus `WEAPON_DEFINITIONS` aus. Damit sind Minen um den toten Gegner (abgelegte Projektile), eine Explosion (Welle) oder Projektile in alle Richtungen abgedeckt, ohne eigenen Effekt für jeden Fall.
- Abgrenzung zum Event Bus: `on_death` ist das eigene Verhalten eines Gegners und gehört direkt in `die()`. Trigger aus der Verkabelung des Spielers, etwa „Gegner getötet → 5 Feuerbälle“, laufen später über den Event Bus, weil der Gegner davon nichts wissen soll.
- Begriffe: „Effekt“ steht für Effekte beim Tod und für Statuseffekte. Die Todesanimation ist ein Objekt `Animation`.
```

### A-004 – 09.12.2026 – Trefferblitz und Todesanimation

- **Herkunft:** Abschnitt 12
- **Grund:** Beides umgesetzt; der Trefferblitz als Farbtausch statt weiß mit 80 % Deckkraft.

```text
- `[Geplant]` Getroffene Gegner blinken kurz auf: Sie werden bei einem Treffer kurz weiß überzeichnet, mit 80 % Deckkraft.
- `[Geplant]` Todesanimation: Gegner zerbröseln in kleine Brocken ihrer Farbe, die kurz auseinanderfliegen, nach oben wegtreiben, durchsichtig werden und verschwinden. Umsetzung als eigenes Objekt `Animation` ohne Hitbox, Werte pro Gegnertyp in `data/`.
```

### A-005 – 09.12.2026 – Statusangaben in Teil III

- **Herkunft:** Abschnitte 13, 14, 15, 16, 18
- **Grund:** Drehrate, Lenkzeit, Lebensdauer, KI-Arten und Byte umgesetzt; Verweis auf Abschnitt 30 ersetzt durch `docs/architecture.md`.

```text
Waffe und Projektil sind getrennt: Die Waffe entscheidet, wann und auf wen gefeuert wird; das Projektil bewegt sich und trifft. Wie das heute im Code umgesetzt ist, steht in Abschnitt 30.

|KI|Wie bewegt sich ein Gegner, damit seine Waffe wirken kann?|`systems/ai.py`, nur `Chaser`|

|Zielsuchend|Feuert im Intervall auf die nächsten Gegner, ein Projektil pro Ziel. Das Projektil verfolgt sein Ziel im Flug. Heute die Rifle.|Zielregel „nächster“, Projektil `Bullet`|

`[Geplant]` Fliegende Projektile (`Bullet`) haben eine **Drehrate** (`projectile_turn_rate`, Grad pro Sekunde). Das Projektil hat eine eigene Flugrichtung, startet in Richtung des Ziels und darf sich pro Frame höchstens um Drehrate × `dt` zum Ziel drehen. Drehrate 0 fliegt gerade, ein sehr hoher Wert verfolgt perfekt, dazwischen fliegt es wie eine Rakete mit Wendekreis, der man ausweichen kann. Gerade und verfolgend sind damit keine zwei Bahnen, sondern zwei Werte desselben Verhaltens. Ob man ausweichen kann, hängt von Drehrate und Geschwindigkeit im Verhältnis zum Spieler ab; ein Projektil mit hoher Drehrate muss man parieren. Stirbt das Ziel, fliegt das Projektil in seiner letzten Richtung weiter. Die Richtung ist ein eigener Richtungsvektor `direction`; die Geschwindigkeit kommt getrennt aus `projectile_speed`. Das Projektil verschwindet bei Kollision (`on_hit()`) oder am Ende seiner Lebensdauer, nicht mehr am Zielpunkt. Bei mittlerer Drehrate kann es dauerhaft um sein Ziel kreisen, weil der Wendekreis zu groß ist; das ist gewollt, denn wer wieder losläuft, wird möglicherweise doch noch getroffen.

`[Geplant]` Jedes Projektil hat eine Lebensdauer und verschwindet danach. Eine maximale Strecke ist nicht nötig, weil sie sich bei fester Geschwindigkeit aus der Lebensdauer ergibt. Für verfolgende Projektile ist die Lebensdauer die Gegenwehr: Wer lange genug ausweicht, entkommt ihnen. Weitere Gegenmittel sind eine unterbrochene Sichtlinie, später durch Wände, und das Parieren.

|fliegend mit Drehrate|eigene Flugrichtung, dreht sich höchstens um die Drehrate zum Ziel; 0 = gerade, hoch = verfolgend, dazwischen Rakete. Fliegt bis zum Ende seiner Lebensdauer und verschwindet nicht an der Stelle, an der das Ziel stand|`Bullet` verfolgt heute perfekt, Drehrate geplant|

Umgesetzt ist das Bit, geplant das Byte, alle anderen Zeilen sind Ideen.

|Bit|Welle (`wave`)|verfolgt den Spieler, bleibt beim Aufladen stehen (`chaser`)|
|Byte|Fernkampfwaffe mit Aufladezeit und geradem Projektil, damit der Angriff angekündigt und ausweichbar ist. Die Rifle passt nicht, weil ihre Kugel verfolgt und ohne Vorwarnung feuert.|hält Abstand zum Spieler|
```

### A-006 – 09.12.2026 – Optik der Projektile

- **Herkunft:** Abschnitt 16, Optik
- **Grund:** Ersetzt durch Projektilstile (warm/kühl) statt Farben pro Waffe.

```text
### Optik `[Geplant]`

Die Kugel der Rifle bekommt Füllung und Rand statt einer einzigen Farbe (`projectile_border_color` im Eintrag der Waffe).
```

### A-007 – 09.12.2026 – Teil IV Technik, Momentaufnahme vom 06.12.2026

- **Herkunft:** Teil IV, Abschnitte 25 bis 32
- **Grund:** Der Ist-Zustand steht nur noch in `docs/architecture.md`. Der Geplante Teil (Abschnitt 31) und das Ziel-Klassendiagramm stehen weiter in Teil IV, Abschnitte 27 und 29; im Zieldiagramm ist `Kiter` durch `Ranger` und `Idle` ersetzt und `DeathEffect` als Funktion statt Strategy markiert.

````text
# Teil IV – Technik

Momentaufnahme vom 06.12.2026. Maßgeblich ist `docs/architecture.md` im Repo; weicht dieser Teil davon ab, gilt die Datei im Repo.

Abschnitte 25 bis 30 sind `[Umgesetzt]`, Abschnitt 31 ist `[Geplant]`.

## 25. Projektstruktur

```
main.py                 Einstiegspunkt, ruft run_game() auf
game/
  config.py             allgemeine Grundwerte: Debug, Fenster, Grafik, Raster, Kamera, Assets
  game_loop.py          Initialisierung, Sprite-Groups, Spielschleife
  data/                 nur Definitionen (Dictionaries), keine Logik
    enemies.py          ENEMY_DEFINITIONS
    weapons.py          WEAPON_DEFINITIONS
    players.py          PLAYER_DEFINITION
    maps.py             MAP_DEFINITIONS
  objects/              alles, wovon es Instanzen im Spiel gibt
    game_object.py      GameObject: Anmeldung in den Groups, Position, Form, Kollision
    player.py           Player
    enemy.py            Enemy: baut sich aus einem Eintrag in ENEMY_DEFINITIONS
    weapon.py           Weapon: baut sich aus WEAPON_DEFINITIONS, Takt, Reichweite, Zielwahl
    projectile.py       Projectile (Basis), Bullet, Wave; PROJECTILES ordnet projectile_type der Klasse zu
    map.py              Spielfeld mit festen Grenzen
  systems/              Werkzeuge und Logik über viele Objekte
    shapes.py           Formen ohne Position, collide() für jede Form gegen jede Form
    camera.py           Camera: folgt dem Spieler, liefert den Offset fürs Zeichnen
    grid.py             Hintergrundraster aus Zeichen
    spawner.py          erzeugt Gegner außerhalb des Bildschirms
    collision.py        Körper schieben: separate(), block_player()
    combat.py           can_hit(): Trefferregel, check_hits(): zentrale Trefferprüfung
    ai.py               KI-Klassen, AI_TYPES ordnet ai_type der Klasse zu
assets/                 Schriften, Grafiken, Sounds
docs/                   Architektur, Roadmap
```

Drei Ordner ohne Unterordner: `data/` enthält nur Definitionen für Inhalte, `objects/` alles, wovon es Instanzen im Spiel gibt, und `systems/` alles andere. Neue Gegner und Waffen sind Einträge in `data/`, keine neuen Klassen. `config.py` enthält nur allgemeine Grundwerte; alle Werte werden nur in `__init__` gelesen und nie verändert. Zeiten sind in Sekunden, Strecken in Pixeln, Geschwindigkeiten in Pixeln pro Sekunde.

### Imports

Alle Imports sind absolut und gehen vom Projektordner aus, z. B. `from game.systems.shapes import Rectangle` oder `from game import config as c`. Das Spiel wird deshalb immer vom Projektordner aus gestartet (`uv run main.py`).

Jeder Ordner mit Python-Code enthält eine `__init__.py`. `game/__init__.py` bleibt leer, damit beim Import von `game.config` keine zirkulären Imports entstehen.

## 26. Spielschleife

`run_game()` initialisiert Pygame, legt Fenster, Uhr, Sprite-Groups, Map, Kamera, Spieler, Spawner und Raster an und startet `game_loop()`. Pro Frame:

1. Events verarbeiten (Fenster schließen; im Debug-Modus heilt `Q` den Spieler)
2. `updatable.update(dt)`: Bewegung und Logik aller Objekte; KI und Waffen werden vom Besitzer aufgerufen
3. `separate(enemies)`: überlappende Gegner auseinanderschieben
4. `block_player(player, enemies)`: Gegner können den Spieler nicht verschieben; läuft er in sie hinein, schiebt er sie mit halber Geschwindigkeit
5. `check_hits(projectiles, GameObject.all_objects)`: zentrale Trefferprüfung
6. Kamera folgt dem Spieler, Offset einmal pro Frame berechnen
7. Bildschirm leeren, Raster und alle Objekte aus `drawable` mit dem Offset zeichnen, im Debug-Modus zusätzlich `draw_debug()` (z. B. Reichweite der Waffen)
8. Bild anzeigen, `dt` aus `clock.tick()` berechnen (ohne festes Limit, VSync begrenzt die Bildrate)

`dt` ist die vergangene Zeit in Sekunden. Alle Bewegungen und Timer rechnen mit `dt`, damit die Spielgeschwindigkeit nicht von der Framerate abhängt.

## 27. Sprite-Groups

Jede Klasse hat ein Klassenattribut `containers` mit den Groups, in die neue Exemplare automatisch eingetragen werden. Unterklassen erben es: Wird es auf einer Basisklasse wie `Projectile` gesetzt, landen alle Projektilarten automatisch in den richtigen Groups, ohne dass `game_loop.py` die einzelnen Arten kennen muss. `kill()` entfernt ein Objekt aus allen Groups.

|Group|Inhalt|Zweck|
|---|---|---|
|`updatable`|alles mit `update(dt)`|einmal pro Frame aktualisieren|
|`drawable`|alles mit `draw(screen, offset)`|einmal pro Frame zeichnen, als `LayeredUpdates`|
|`enemies`|Gegner|Wegschieben, Blockieren|
|`projectiles`|Kugeln, Wellen und alle anderen Projektile|Trefferprüfung|
|`GameObject.all_objects`|jedes `GameObject`, unabhängig von `containers`|Zielwahl der Waffen und Trefferprüfung|

## 28. Koordinaten und Darstellung

### Koordinatensysteme

Das Spielfeld ist größer als das Fenster, und die Kamera folgt dem Spieler. Dafür gibt es zwei Koordinatensysteme:

- **Weltkoordinaten:** Position eines Objekts auf dem Spielfeld. Alle Spiellogik (Bewegung, Kollision, Reichweite, Zielsuche) rechnet ausschließlich hier.
- **Bildschirmkoordinaten:** Position auf dem Fenster. Nur das Zeichnen rechnet hier.

```
offset = fenstermitte - kamera_position
bildschirm = welt + offset
```

`Camera.follow()` übernimmt eine Kopie der Spielerposition und begrenzt sie so, dass höchstens `CAMERA_MARGIN` Pixel außerhalb des Spielfelds sichtbar sind. Am Rand bleibt die Kamera stehen, der Spieler läuft allein bis an die Grenze weiter. Objekte bekommen beim Zeichnen den Offset übergeben, statt selbst die Kamera zu kennen.

### Rendering

- Weltpositionen bleiben Floats. Gezeichnet wird bei gerundeter Position plus ganzzahligem Offset (`GameObject.screen_position()`). So landen alle Objekte nach derselben Regel auf Pixeln und zittern nicht gegeneinander.
- VSync über `pygame.SCALED` und `vsync=1`, Bildrate ohne festes Limit.
- Der Spieler wird mit Supersampling gezeichnet: vierfach groß auf eine transparente Fläche, dann mit `smoothscale()` verkleinert. Der Nachkommaanteil der Position wird dabei mitgerechnet, damit er sich auch diagonal ohne Treppeneffekt bewegt. Alle anderen Objekte bleiben pixelgenau.
- Zeichenreihenfolge über Ebenen: `drawable` ist eine `pygame.sprite.LayeredUpdates`. Eine Klasse legt ihre Ebene mit dem Klassenattribut `_layer` fest (Standard 0). Der Spieler liegt auf Ebene 1, damit Projektile unter ihm hervorkommen.
- Farben stehen in den Einträgen in `data/`.
- Das Hintergrundraster besteht aus Zeichen in einer Monospace-Schrift (JetBrains Mono). Zeichen, Gewichte, Farbe und Schriftgröße stehen im Map-Eintrag; Varianten sind „Memory dump“ (Hex-Zeichen, aktiv), „Space“ und „Technical“.

### Spieler

- Der Spieler ist ein Sechseck, die Spitze zeigt die Blickrichtung. Er ist das einzige Objekt, das sich dreht.
- Seine Hitbox ist der Inkreis des Sechsecks. Ein Kreis bleibt beim Drehen gleich, die Ecken haben keine Hitbox.
- Die Lebenspunkte werden im Sechseck angezeigt (siehe Entscheidungen). Nach einem Treffer ist er kurz unverwundbar (`invulnerable_time`).

### Trennung von Logik und Darstellung

Spiellogik arbeitet auf einer flachen 2D-Ebene. Nur `draw()` entscheidet, wie ein Objekt aussieht. Dadurch lässt sich die Optik später austauschen (z. B. pseudo-isometrische geometrische Formen oder eine Portierung nach OpenGL), ohne die Spiellogik anzufassen.

## 29. Formen und Kollision

- Formen: Kreis, Rechteck, Dreieck, Fünfeck, Sechseck. Dreieck, Fünfeck und Sechseck sind regelmäßig, ihre Größe ist der Abstand vom Mittelpunkt zu den Ecken. Dreieck und Fünfeck zeigen mit einer Ecke nach oben, das Sechseck mit Ecken nach links und rechts (oben und unten flach), das Rechteck steht achsenparallel.
- Formen kennen nur ihre Maße, keine Position. Die Position wird bei jedem Aufruf übergeben.
- Die Form ist die Hitbox. Es gibt keine getrennten Hit-, Hurt- oder Pushboxen: Treffer, Wegschieben unter Gegnern und Spieler gegen Gegner benutzen dieselbe Prüfung.
- Formen drehen sich nicht. Ausnahme ist der Spieler, dessen Hitbox ein Kreis ist und deshalb von der Drehung nicht abhängt.
- `collide()` prüft jede Form gegen jede Form. Zuerst werden die Umkreise verglichen, nur bei Überlappung folgt der genaue Test nach dem Separating Axis Theorem. Das Ergebnis ist `None` oder der kürzeste Vektor, der das zweite Objekt aus dem ersten schiebt.
- `GameObject.collides_with(other)` fragt nur, ob sie sich berühren, `GameObject.get_push(other)` liefert den Schiebevektor.
- Gegner: Treffer 1:1 zur Grafik, kein Aufschlag auf Projektilradien. Treffen soll großzügig wirken.
- Spieler: Hitbox bewusst kleiner als die Grafik. Getroffen werden soll fair wirken. Die Hitbox hängt nicht vom Aussehen ab; Skins und angebaute Teile des Antriebs (Ketten, Düsen, Beine) haben keine eigene Hitbox.
- Später nötig: räumliches Raster (Broad Phase), sobald die Gegnerzahlen steigen, weil `separate()` und `check_hits()` heute alle gegen alle prüfen. Tunneling bei sehr schnellen Projektilen beachten.

## 30. Kampfsystem

### Data-Driven Design

Komposition und Konfiguration statt tiefer Vererbung.

- Es gibt eine Klasse `Enemy`. Gegnertypen sind Einträge in `ENEMY_DEFINITIONS`; der Schlüssel ist der Name des Typs. `Enemy` liest den Eintrag und baut sich daraus zusammen. `Player` baut sich auf dieselbe Weise aus `PLAYER_DEFINITION`, `Map` aus einem Eintrag in `MAP_DEFINITIONS`.
- Code braucht nur, was Verhalten hat:
    - Form: Objekt aus `shapes.py`. Der Eintrag nennt die aktive Form in `"shape"` und hat unter `"shapes"` einen eigenen Wertesatz für jede Form.
    - KI (`ai_type`): eine Klasse pro Verhaltensart, z. B. Verfolger, Abstandhalter.
    - Waffen: Objekte, im Eintrag beim Namen genannt.
- Alles andere sind Werte.

Beispiel für den Aufbau eines Gegnereintrags (Werte sind Platzhalter):

```python
ENEMY_DEFINITIONS = {
    "bit": {
        "max_health": ...,
        "speed": ...,
        "shape": "rectangle",
        "shapes": {"circle": {"radius": ...}, "rectangle": {"width": ..., "height": ...}, ...},
        "color": ...,
        "border_color": ...,
        "flying": False,
        "tags": {"enemy"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "chaser",
        "weapons": ["wave"],
    },
}
```

### Waffen und Projektile im Code

- Waffen folgen demselben Muster (`WEAPON_DEFINITIONS`). Ein Angriff ist dadurch nicht an einen Träger gebunden: Spieler und Gegner tragen dieselben Waffen. Die Waffe braucht vom Besitzer nur `position` und `target_tags`.
- Eine Waffe durchläuft den Zyklus `ready → charging → fire → cooldown → ready`. Im Zustand `ready` sucht `select_targets()` die gültigen Ziele in Reichweite, sortiert sie nach Abstand und nimmt die ersten `projectile_count`. Danach lädt die Waffe `charge_time` Sekunden auf. Mit `stand_while_charging` bleibt der Besitzer dabei stehen; die KI fragt das über `is_rooting()` ab. Am Ende erzeugt `fire()` für jedes noch lebende Ziel ein Projektil der Klasse `projectile_type`.
- Felder eines Waffeneintrags: `projectile_type`, `tags` (Angriffsart), `reach`, `line_of_sight`, `charge_time`, `stand_while_charging`, `cooldown`, `damage`, `range`, `projectile_count` und die Projektilwerte `projectile_shape`, `projectile_shapes`, `projectile_speed` bzw. `projectile_lifetime`, `projectile_color`. `line_of_sight` wird noch nicht geprüft, weil es keine Wände gibt.
- Projektile erben von `Projectile` und lesen ihre Werte aus den `projectile_*`-Feldern. `Bullet` verfolgt sein Ziel, fliegt nach dessen Tod zur letzten bekannten Position und verschwindet beim ersten Treffer (Rifle). `Wave` wächst während ihrer Lebensdauer von der Position des Besitzers auf volle Größe und bewegt sich mit ihm (Bit).
- Die KI eines Gegners entscheidet die Bewegung und darf den Zustand seiner Waffen lesen und später steuern.

### Tags

Jedes Objekt, das getroffen werden kann (Spieler, Gegner, Bodeneffekt), hat:

- `tags`: was das Objekt ist, z. B. `{"enemy"}`
- `flying`: Ebene, `True` (fliegend) oder `False` (am Boden), nie beides. Standard ist `False`.
- `immunities`: wogegen es immun ist, z. B. `{"melee"}`

Wer angreift, hat zusätzlich:

- `target_tags` (Träger): welche Fraktionen er treffen will, z. B. `{"player"}`. Waffen und Projektile übernehmen sie vom Träger.
- `reach` (Waffe): welche Ebenen die Waffe erreicht, z. B. `{"grounded", "flying"}` oder für Bodeneffekte `{"grounded"}`. Projektile übernehmen sie von der Waffe.
- `tags` (Waffe): die Angriffsart, z. B. `{"ranged"}`. Projektile übernehmen sie von der Waffe.

`can_hit(attacker, target)` in `systems/combat.py` erlaubt einen Treffer, wenn alle Bedingungen erfüllt sind:

1. Das Ziel ist weder der Angreifer noch sein Träger.
2. Fraktion: `target_tags` des Angreifers und `tags` des Ziels haben ein gemeinsames Element.
3. Ebene: `reach` des Angreifers enthält die Ebene des Ziels (`"flying"` oder `"grounded"`).
4. Immunität: `tags` des Angreifers und `immunities` des Ziels haben kein gemeinsames Element.

Fraktion und Ebene werden getrennt geprüft, weil der Träger entscheidet, wen er angreifen will, die Waffe aber, was sie erreicht. Waffen, Nah- wie Fernkampf, und Explosionen erreichen beide Ebenen. `flying` bedeutet nur, dass ein Objekt von Bodeneffekten nicht betroffen ist und nichts am Boden auslöst (Minen, Trittschalter, Giftpfützen); diese haben `reach` `{"grounded"}`.

Grundvokabular:

- Fraktionen: `player`, `enemy`, `hazard` (Umweltgefahren wie Minen), `destructible` (zerstörbare Kisten und Barrieren)
- Ebenen (für `reach`, nicht in `tags`): `grounded`, `flying`
- Angriffsart: `melee`, `ranged`

Zustände ändern Tags zur Laufzeit. Beispiel Verwirrung: Der Gegner bekommt `"enemy"` zusätzlich in seine `target_tags`. Beispiel Unsichtbarkeit: Das Ziel bekommt ein Tag wie `"invisible"`, das bestimmte Waffen ausschließt.

### Trefferablauf

Erkennen, Regel und Wirkung sind getrennt:

1. **Erkennen (zentral):** `check_hits()` prüft jeden Frame alle Projektile gegen alle Objekte: Tag-Regel (`can_hit`), dann Kollision (Form gegen Form).
2. **Reaktion (Angriffs-Objekt):** `on_hit(target)`: Das Angriffs-Objekt bekommt den Treffer gemeldet und entscheidet selbst, was folgt: verschwinden, weiterfliegen, sich das Ziel merken. Jedes Projektil trifft jedes Ziel höchstens einmal und hält dafür die Menge `hit_targets`.
3. **Wirkung (Ziel):** Das Ziel wendet den Schaden in `take_damage(amount, source)` an. Unverwundbarkeit, Schild und später Resistenzen liegen beim Ziel. Der Tod eines Gegners läuft über `die()`.

### Körper und Blockieren

- `separate()` prüft jedes Gegnerpaar einmal und schiebt überlappende Gegner je um die Hälfte der Überlappung auseinander.
- `block_player()`: Gegner können den Spieler nicht verschieben. Läuft er in einen Gegner hinein, wird die Hälfte seiner Bewegung in diesem Frame zurückgenommen, er schiebt also mit halber Geschwindigkeit. Danach wird jeder überlappende Gegner vollständig aus dem Spieler geschoben.

## 31. Geplante Architektur

### Komposition statt Vererbung

- `Player` ist eine Hülle mit Position, Lebenspunkten, Begrenzung auf das Spielfeld, `update` und `draw`. Was einen Charakter ausmacht, bekommt er von außen übergeben.
- **Charakterdefinition als Daten:** Name, Grundwerte, Startausrüstung, Farbe, Form. Charaktere, die sich nur in Werten unterscheiden, brauchen keine eigene Klasse. Heute umgesetzt als `PLAYER_DEFINITION`.
- **Strategy-Muster** für austauschbares Verhalten:
    - Antrieb (Beine, Räder, Ketten, Schweben) als eigene Klassen mit gemeinsamer Methode. Er ist Teil der Ausrüstung.
    - Mobilitätsmodul ebenso als austauschbares Objekt.
    - Eine Strategy-Klasse wird erst eingeführt, wenn es die zweite Variante gibt.

### Werte und Modifikatoren

- Werte aus `config.py` und `data/` sind Grundwerte und werden nie verändert.
- Endwert = (Grundwert + Summe der festen Boni) × (1 + Summe der Prozentboni).
- Ausrüstung, Meta-Progression, Modulschaden und spätere Run-Boni sind nur verschiedene Quellen für Modifikatoren.
- Regel: Grundwerte werden nur in `__init__` gelesen und Instanzattributen zugewiesen. Die Logik arbeitet ausschließlich mit `self.…`. So bleibt der spätere Umbau auf berechnete Werte auf eine Stelle beschränkt.

### Ereignisse

- Ereignisse werden als Objekte an einen zentralen **Event Bus** geschickt (Observer- bzw. Publish/Subscribe-Muster).
- Ein Ereignis hat einen Typ (z. B. `enemy_killed`, `player_damaged`, `shield_hit`) und trägt alle zugehörigen Daten als Attribute mit: Gegner, Position, Schadensquelle, Waffe, Zeitpunkt.
- Ein Trigger meldet sich für einen Ereignistyp an und besteht aus einer Bedingung und einer Wirkung.
- Ausgelöste Ereignisse werden über eine **Warteschlange im nächsten Frame** verarbeitet und nicht sofort rekursiv. Endlosschleifen werden dadurch zu einem Effekt, der jeden Frame feuert, statt zum Absturz zu führen. Begrenzung über Abklingzeiten pro Trigger.
- Modulschaden, Fortschrittsleiste und Kill-Zähler hängen sich an Ereignisse.
- Jede Zustandsänderung läuft über genau eine Methode (`take_damage()`, `die()`), nie über `kill()` direkt im Game Loop. `take_damage()` bekommt neben dem Betrag auch die Quelle.

### Statuseffekte und Bewegung

- Statuseffekte hängen am Objekt und werden mit `dt` aktualisiert (Abschnitt 20).
- Die Bewegung eines Objekts fragt künftig am Besitzer ab, ob und wie schnell er sich bewegen darf. Waffen (`is_rooting()`) und Effekte beantworten diese Frage gemeinsam.

## 32. Klassendiagramme

### Aktueller Stand

```mermaid
classDiagram
    direction TB

    class Sprite {
        <<pygame>>
        kill()
        alive()
    }

    class GameObject {
        all_objects
        containers
        position
        shape
        flying
        update(dt)
        draw(screen, offset)
        draw_shape(screen, offset, color, width)
        screen_position(offset)
        collides_with(other)
        get_push(other)
    }

    class Player {
        definition
        bounds
        facing
        speed
        last_move
        health
        max_health
        invulnerable_timer
        tags
        target_tags
        immunities
        weapons
        update(dt)
        draw(screen, offset)
        take_damage(amount, source)
        heal(amount)
        move(dt)
        clamp_to_bounds()
    }

    class Enemy {
        name
        definition
        target
        health
        max_health
        speed
        tags
        target_tags
        immunities
        ai
        weapons
        update(dt)
        draw(screen, offset)
        take_damage(amount, source)
        die()
    }

    class Map {
        definition
        border_color
        draw(screen, offset)
        get_rect()
    }

    class Projectile {
        weapon
        owner
        target
        damage
        tags
        target_tags
        reach
        hit_targets
        on_hit(target)
    }
    class Bullet
    class Wave

    class Weapon {
        definition
        owner
        projectile_class
        tags
        reach
        damage
        range
        charge_time
        stand_while_charging
        cooldown
        projectile_count
        state
        timer
        chosen_targets
        update(dt)
        is_rooting()
        select_targets()
        fire()
        draw_debug(screen, offset)
    }

    class Chaser {
        owner
        update(dt)
    }

    class Spawner {
        enemy_names
        target
        bounds
        spawn_distance
        interval
        update(dt)
        find_position()
    }

    class Camera {
        position
        center
        bounds
        follow(target)
        offset()
    }

    class Grid {
        bounds
        cells
        glyphs
        draw(screen, offset)
        generate()
    }

    class ConvexPolygon {
        corners
        axes
        get_points(position)
    }
    class Circle
    class Rectangle
    class RegularPolygon
    class Triangle
    class Pentagon
    class Hexagon

    Sprite <|-- GameObject
    Sprite <|-- Spawner
    GameObject <|-- Player
    GameObject <|-- Enemy
    GameObject <|-- Map
    GameObject <|-- Projectile
    Projectile <|-- Bullet
    Projectile <|-- Wave
    ConvexPolygon <|-- Rectangle
    ConvexPolygon <|-- RegularPolygon
    RegularPolygon <|-- Triangle
    RegularPolygon <|-- Pentagon
    RegularPolygon <|-- Hexagon

    GameObject *-- Circle : shape
    GameObject *-- ConvexPolygon : shape
    Player o-- Weapon : weapons
    Enemy o-- Weapon : weapons
    Enemy *-- Chaser : ai
    Weapon --> GameObject : owner
    Weapon ..> Projectile : creates
    Chaser ..> Weapon : is_rooting()
    Enemy --> Player : target
    Spawner ..> Enemy : creates
    Camera --> Map : bounds
    Grid --> Map : bounds
    Player --> Map : bounds
```

### Ziel

Namen von Klassen, die es noch nicht gibt, sind Platzhalter. Gegner- und Waffentypen bleiben Einträge in `data/` und werden keine Unterklassen.

```mermaid
classDiagram
    direction TB

    class GameObject {
        position
        shape
        effects
        can_move()
        can_act()
        speed_multiplier()
    }

    class Player {
        health
        weapons
        drive
        mobility
        take_damage(amount, source)
    }
    class Enemy {
        health
        ai
        weapons
        take_damage(amount, source)
        die()
    }

    class Drive {
        <<Strategy>>
        move(player, dt)
    }
    class Legs
    class Wheels
    class Tracks
    class Hover

    class MobilityModule {
        <<Strategy>>
        activate(player)
    }

    class AI {
        <<Strategy>>
        update(dt)
    }
    class Chaser
    class Kiter

    class Weapon {
        owner
        target_rule
        update(dt)
    }
    class TargetRule {
        <<Strategy>>
        select(weapon)
    }

    class Projectile {
        damage
        source
        on_hit(target)
    }
    class Bullet
    class Wave
    class Beam
    class Explosion

    class StatusEffect {
        duration
        blocks_movement
        blocks_actions
        speed_factor
        update(dt)
    }

    class Animation {
        <<ohne Hitbox>>
    }

    class DeathEffect {
        <<Strategy>>
        apply(enemy)
    }

    class Stat {
        base
        modifiers
        value()
    }
    class Modifier {
        flat
        percent
        source
    }

    class EventBus {
        subscribe(event_type, handler)
        emit(event)
        process()
    }
    class Event {
        type
        data
    }
    class Trigger {
        event_type
        condition
        effect
        cooldown
    }

    GameObject <|-- Player
    GameObject <|-- Enemy
    GameObject <|-- Projectile
    GameObject <|-- Animation
    Projectile <|-- Bullet
    Projectile <|-- Wave
    Projectile <|-- Beam
    Projectile <|-- Explosion
    Drive <|.. Legs
    Drive <|.. Wheels
    Drive <|.. Tracks
    Drive <|.. Hover
    AI <|.. Chaser
    AI <|.. Kiter

    GameObject o-- StatusEffect : effects
    Player o-- Weapon : weapons
    Player o-- Drive : drive
    Player o-- MobilityModule : mobility
    Enemy o-- Weapon : weapons
    Enemy *-- AI : ai
    Enemy o-- DeathEffect : on_death
    Weapon *-- TargetRule : target_rule
    Weapon ..> Projectile : creates
    Projectile ..> StatusEffect : applies
    Stat o-- Modifier
    Weapon --> Stat : stats
    Player --> Stat : stats
    EventBus o-- Trigger
    EventBus ..> Event : dispatches
    Enemy ..> EventBus : enemy_killed
    Player ..> EventBus : player_damaged
    Projectile ..> EventBus : projectile_hit
```
````

### A-008 – 09.12.2026 – Inhaltsangabe, Einleitung zu Teil V, Überschrift des Anhangs

- **Herkunft:** Inhalt, Teil V, Anhang
- **Grund:** Anhang in A (Einrichtung) und B (Änderungsprotokoll) geteilt; Entscheidungen tragen ab jetzt ein Datum.

```text
- **Anhang:** Einrichtung und Start

Grundsatzentscheidungen mit Begründung, in der Reihenfolge, in der sie getroffen wurden. Ersetzte Entscheidungen bleiben stehen und verweisen auf ihre Nachfolger.

# Anhang – Einrichtung und Start
```

### A-009 – 09.12.2026 – Verweise auf `docs/architecture.md` als einzige Quelle des Ist-Zustands

- **Herkunft:** Kopf, Inhalt, Einleitung zu Teil IV
- **Grund:** `docs/architecture.md` wird auf das Nötigste gekürzt; der ausführliche technische Stand steht jetzt in Abschnitt 30.

```text
Dieses Dokument ist die Sammlung aller Ideen, Pläne und Entscheidungen. Es liegt bewusst außerhalb des Repos. Der Ist-Zustand des Codes steht nur in `docs/architecture.md` im Repo, die Reihenfolge der Umsetzung in `docs/ROADMAP.md`. Was hier `[Umgesetzt]` ist, ist dort im Detail beschrieben; weicht etwas ab, gilt der Code.

- **Teil IV – Darstellung, Sound und Technik:** 25 Darstellung und Effekte · 26 Sound und Musik · 27 Geplante Architektur · 28 Weitere technische Vorhaben · 29 Klassendiagramm (Ziel)

Der Ist-Zustand des Codes steht nur in `docs/architecture.md` im Repo: Projektstruktur, Spielschleife, Sprite-Groups, Koordinaten und Darstellung, Farbkonzept, Formen und Kollision, Kampfsystem, Maps und Testraum. Dieser Teil hält die Grundsätze für Darstellung und Sound fest und sammelt, was technisch geplant oder als Idee notiert ist.
```

### A-010 – 09.12.2026 – Rollenverteilung vom 07.12.2026

- **Herkunft:** Anhang C, Arbeitsweise
- **Grund:** Ersetzt durch „Wer den Code schreibt“: Standard ist, dass René schreibt; auf seine Bitte setzt Claude ohne Rückfrage um. Eine feste Aufteilung nach Bereichen hätte neue Widersprüche erzeugt.

```text
### Rollenverteilung (Vorschlag vom 07.12.2026)

Aus der Abschlussbesprechung des Meilensteins „Kampf“: Zeichnen mit Formen und Vektorrechnung abzugeben, ist eine vernünftige Arbeitsteilung. Spiellogik und Architektur, ab dem Testraum und dem Event-System, schreibt René selbst.
```

### A-011 – 09.12.2026 – Warteschlange „im nächsten Frame“

- **Herkunft:** Abschnitt 27, Ereignisse
- **Grund:** Präzisiert: Die Warteschlange wird im selben Logikschritt abgearbeitet, nur neu entstehende Ereignisse kommen in die nächste Runde; Tempo von Ketten über Abklingzeiten in Sekunden statt über die Bildrate.

```text
- Ausgelöste Ereignisse werden über eine **Warteschlange im nächsten Frame** verarbeitet und nicht sofort rekursiv. Endlosschleifen werden dadurch zu einem Effekt, der jeden Frame feuert, statt zum Absturz zu führen. Begrenzung über Abklingzeiten pro Trigger.
```

### A-012 – 09.12.2026 – Status von „Spielschleife und Zeit“

- **Herkunft:** Abschnitt 27
- **Grund:** Am selben Tag umgesetzt.

```text
### Spielschleife und Zeit `[Geplant]` (09.12.2026)
```

### A-013 – 10.12.2026 – Stand-Angabe im Kopf

- **Herkunft:** Kopf
- **Grund:** Neuer Stand nach dem Event-System und der Besprechung vom 10.12.2026.

```text
Stand: 09.12.2026.
```

### A-014 – 10.12.2026 – Unverwundbarkeit nach einem Treffer

- **Herkunft:** Abschnitt 3, Schild, Lebenspunkte und Modulschaden
- **Grund:** Unverwundbarkeit nach einem Treffer entfernt, jeder Treffer zählt.

```text
Lebenspunkte des Spielers mit Anzeige im Sechseck und kurzer Unverwundbarkeit nach einem Treffer sind `[Umgesetzt]`, Schild und Modulschaden fehlen noch.
```

### A-015 – 10.12.2026 – Schalter für laufende Zustände, `PRINT_EVENTS`

- **Herkunft:** Abschnitt 27, Ereignisse, Umsetzung
- **Grund:** Schalter verworfen (laufende Zustände werden nicht gemeldet); `PRINT_EVENTS` in `LOG_RAW_EVENTS` umbenannt.

```text
- `[Geplant]` Laufende Zustände (Bewegung, Zielen) werden nur gemeldet, wenn ein Schalter in `config.py` es einschaltet; standardmäßig aus.
- `[Umgesetzt]` `PRINT_EVENTS` in `config.py` (standardmäßig `False`): `call_subscribers()` gibt jede Meldung zusätzlich roh aus, mit allen Typen und allen Daten.
```

### A-016 – 10.12.2026 – Status von „Objekte, Systeme und Kampfregeln“

- **Herkunft:** Abschnitt 27
- **Grund:** Am selben Tag umgesetzt.

```text
### Objekte, Systeme und Kampfregeln `[Geplant]` (10.12.2026)
```

### A-017 – 11.12.2026 – Lage des Dokuments im Kopf

- **Herkunft:** Kopf
- **Grund:** Das Dokument liegt seit 11.12.2026 im Repo.

```text
Dieses Dokument ist die Sammlung aller Ideen, Pläne und Entscheidungen und die vollständige Referenz des Projekts. Es liegt bewusst außerhalb des Repos. Im Repo stehen nur die knappe Arbeitsgrundlage `docs/architecture.md` und der aktuelle Plan `docs/ROADMAP.md`. Den ausführlichen technischen Stand hält Abschnitt 30 fest; weicht etwas vom Code ab, gilt der Code.
```

### A-018 – 11.12.2026 – Pflegeregel 7

- **Herkunft:** Kopf, Pflege dieses Dokuments
- **Grund:** Claude liest das Dokument auch beim Tagesabschluss, dann nur die betroffenen Stellen.

```text
7. **Backlog nur hier.** Die Roadmap im Repo enthält nur, was aktuell geplant ist. Alles andere steht im Backlog (Teil VIII) und wird erst in die Roadmap geholt, wenn es drankommt. Claude liest dieses Dokument nur, wenn es ausdrücklich angehängt oder genannt wird; zu viel Planung im Arbeitskontext schadet der Arbeit am aktuellen Schritt.
```

### A-019 – 11.12.2026 – „Wo was steht“: Gesamtdokumentation in Obsidian

- **Herkunft:** Anhang C, Wo was steht
- **Grund:** Das Dokument liegt seit 11.12.2026 im Repo; Obsidian nicht mehr maßgeblich.

```text
- **Gesamtdokumentation (dieses Dokument, Obsidian):** vollständige Wissensquelle mit Ideen, Entscheidungen, Backlog, technischem Stand, Archiv und Protokoll.
```

## B. Aus der Git-Historie geborgen

Am 09.12.2026 wurden alle Änderungen an `.md`-Dateien im Repo bit-survivors seit dem 24.11.2026 durchsucht (`docs/concept.md`, `decisions.md`, `enemies.md`, `weapons.md`, `class-diagrams.md`, `ROADMAP.md`, `README.md`). Hier steht, was dort gestrichen wurde und weder im Repo noch in diesem Dokument stand. Wortlaut wie im Repo, mit Commit, Datum und Datei. Nicht übernommen sind erledigte Arbeitsschritte und frühere Beschreibungen des Codes; sie stehen weiter in der Git-Historie.

### B-01 – Energie und Knotenkarte `[Verworfen]`

Verworfen durch die Entscheidung „Keine Energie für die Bewegung im Level“ (Teil V). Die Entscheidung fasst die Idee nur zusammen, die Einzelheiten standen nur hier.

```text
[29f8de9, 02.12.2026, docs/concept.md]
- Ein Run besteht aus mehreren kurzen Maps, die auf einer Knotenkarte mit Abzweigungen angeordnet sind (Vorbild: Slay the Spire).
- Energie ist die Ressource für die Bewegung auf der Knotenkarte, unabhängig von der Kampfkraft.
- Neue Knoten freischalten kostet Energie. Über bereits freigeschaltete Knoten läuft man kostenlos hin und her, z. B. zurück zu einem früher entdeckten Tresor.
- Die Grundenergie reicht genau für den direkten Weg zum Boss (pro Ebene ein Knoten).
- Zusätzliche Energie findet man unterwegs. Sie schaltet Seitenarme frei: zusätzliche Maps, Tresore, Händler, Nebenausgänge.
- Wer ohne Zusatzenergie einen Seitenarm öffnet, braucht dort neue Energie, um den Boss noch zu erreichen. Erkunden ist damit eine Wette.
- **Energie:** zusätzliche Energie für die Knotenkarte.
3. **Energie aufgebraucht:** Der Run endet. Zufällig gerettet werden höchstens ein Gegenstand und ein ausgewürfelter Anteil an Materialien.
Balancing-Regel: Das Ergebnis von Stufe 3 muss im Durchschnitt deutlich unter Stufe 2 liegen. Sonst wird absichtliches Verhungern zur Farmstrategie.
- An einem Tresorknoten kann genau ein Gegenstand aus dem Inventar ins Lager geschickt werden, vollständig mit allen Zusatzeffekten.
- Tresorknoten erscheinen zufällig auf der Knotenkarte und sind nicht garantiert.
- Ziel: Findet der Spieler eine Marke und einen wertvollen Gegenstand, steuert er bewusst einen Tresorknoten an. Dafür muss einer auf dem verbleibenden Weg oder auf bereits freigeschalteten Knoten liegen, oder er schaltet mit Energie einen Weg dorthin frei.
- Die Energie für die Knotenkarte ist von der Kampfkraft getrennt. Erkunden bringt Möglichkeiten, keine Stärke.

[29f8de9, 02.12.2026, docs/ROADMAP.md]
- [ ] Knotenkarte mit Ebenen und Abzweigungen, Weg wählen
- [ ] Energie: Freischalten kostet Energie, Grundenergie reicht für den direkten Weg, freigeschaltete Knoten frei begehbar
- [ ] Knotentypen: Kampf, Rast (heilen), Energie
- [ ] Run-Ende bei leerer Energie mit zufälliger Teilrettung
- [ ] Tresorknoten: ein Gegenstand gegen Marke und Währung ins Lager

[35adc4a, 04.12.2026, docs/decisions.md, letzte Fassung im Repo]
## Keine Energie für die Bewegung im Level
Geplant war eine Energie, die das Freischalten neuer Räume kostet und gerade für den direkten Weg zum Boss reicht. Das Erkunden hat aber schon einen Preis: Lebenspunkte regenerieren nicht, und jeder zusätzliche Kampfraum kann Lebenspunkte und Module kosten. Die Energie hätte außerdem ein eigenes Run-Ende bei leerer Energie gebraucht, samt Regeln gegen absichtliches Verhungern als Farmstrategie. Stattdessen ist der Hauptweg immer offen, und optionale Räume werden mit Schlüsselkarten geöffnet. Ob das Level als Knotenkarte oder als Räume mit Türen dargestellt wird, ist davon unabhängig und wird in Meilenstein 10 entschieden.
```

### B-02 – Gegenstände mit Stufen und Fusion im Run `[Verworfen]`

Verworfen durch „Build aus Ausrüstung, Run als Prüfung“ (Teil V); dort ist die Idee nur als „Stufen und Fusionen“ erwähnt.

```text
[34e284d, 02.12.2026, ROADMAP.md]
- [ ] Gegenstände mit Stufen bis zu einer Maximalstufe
- [ ] Fusion: Gegenstände auf Maximalstufe lassen sich zu neuen Waffen kombinieren

[34e284d, 02.12.2026, docs/weapons.md]
- Bestimmte Kombinationen auf Maximalstufe fusionieren zu einer neuen Waffe.
```

### B-03 – Manuelles Schießen `[Verworfen]`

Ersetzt am 01./02.12.2026 durch automatisch feuernde Waffen (Abschnitt 13).

```text
[34e284d, 02.12.2026, docs/weapons.md]
`Shot` (`game/weapons/shot.py`) ist ein Projektil, das geradeaus fliegt. Der Spieler feuert es manuell in Blickrichtung ab, mit einem Cooldown (`PLAYER_SHOOT_COOLDOWN_SECONDS`).

[d6aa42d, 01.12.2026, ROADMAP.md]
- [ ] Standardwaffe (heutiger Shot) feuert automatisch im eigenen Intervall auf den nächsten Gegner; manuelles Schießen entfällt
```

### B-04 – Byte zerfällt bei Treffer `[Verworfen]`

Frühe Fassung aus dem Asteroids-Erbe. Heute zerfällt das Byte beim Tod (Abschnitt 9).

```text
[34e284d, 02.12.2026, docs/enemies.md]
- **Byte:** größer, zerfällt bei Treffer in mehrere kaputte Bits (Teil-Mechanik der Asteroiden, thematisch begründet).
```

### B-05 – Spielbare Schleife, Spielzustände und HUD `[Idee]`

Am 04.12.2026 aus der Roadmap gestrichen; heute steht dort nur „Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps“. Game Over wurde ausdrücklich gestrichen („game over dropped“), der Grund ist nicht festgehalten. Zurück im Haupttext: Abschnitt 3, Maps und Fortschrittsleiste.

```text
[35adc4a, 04.12.2026, docs/ROADMAP.md]
Leitlinie: Erst eine spielbare Schleife (Map → Fortschritt → Ende), dann die Systeme, auf denen Ausrüstung und Verkabelung aufbauen, dann Inhalte und Levelaufbau.
- [ ] Fortschrittsleiste statt XP: Kampfraum ist bei einer festgelegten Zahl an Kills geschafft. Für den Anfang spawnt eine feste Zahl an Gegnern (z. B. 20), die Map ist geschafft, wenn alle getötet sind
- [ ] Spielzustände: Kampf, Map geschafft, Game Over
- [ ] HUD: Fortschrittsleiste, Kill-Zähler, Zeit (die Lebensanzeige sitzt im Spieler, siehe Meilenstein 2)

[a357af0, 04.12.2026, docs/ROADMAP.md]
- [ ] Game Over als Spielzustand statt Programmende
```

### B-06 – Slime-Hüpfen und Lebensbalken über Gegnern `[Idee]`

Am 04.12.2026 aus der Roadmap gestrichen, nicht verworfen. Zurück im Haupttext: Abschnitte 12 und 25.

```text
[34e284d, 02.12.2026, ROADMAP.md]
- [ ] Slime-Hüpfen: Gegner federn beim Laufen leicht, Breite und Höhe ändern sich periodisch gegeneinander (gedrückt/gestreckt), dezent statt übertrieben

[35adc4a, 04.12.2026, docs/ROADMAP.md]
- [ ] Slime-Hüpfen: Gegner federn beim Laufen leicht, Breite und Höhe ändern sich periodisch gegeneinander, dezent
- [ ] Lebensbalken über Gegnern: erscheint erst nach dem ersten Schaden, schlichter Balken ohne Zahlen, Höhe und Abstand zum Gegner wie die Randstärke. Gelb, unter 30 % rot als Anzeige für eine spätere Execute-Mechanik. Entfällt, falls es den Bildschirm zu unruhig macht
```

### B-07 – Laserstrahl und Geschütze mit Sichtkegel `[Idee]`

Am 04.12.2026 aus der Roadmap gestrichen. Der Ablauf des Laserstrahls ist zurück in Abschnitt 15; die Geschütze stehen gekürzt unter „Sicherheitssysteme“ in Abschnitt 10.

```text
[35adc4a, 04.12.2026, docs/ROADMAP.md]
- [ ] **Laserstrahl:** erst dünne Ziellinie als Vorwarnung, dann feuert der Strahl schlagartig, wird kurz sehr breit und verschwindet. Hitbox als Kapsel (Strecke + Radius), Breite folgt der Animation
- [ ] **Geschütze mit Sichtkegel:** fährt der Spieler in den Kegel, ertönt ein Warnton und das Geschütz schießt. Man kann es zerstören oder den Kegel umfahren, um gar nicht erst entdeckt zu werden
```

### B-08 – Levelthemen `[Idee]`

Am 04.12.2026 aus der Roadmap gestrichen. Zurück im Haupttext: Abschnitt 3.

```text
[35adc4a, 04.12.2026, docs/ROADMAP.md]
- [ ] Levelthemen mit eigener Struktur für Ränder und Wände
```

### B-09 – Effekte über das Event-System, Mündungsring `[Idee]`

Zurück im Haupttext: Abschnitte 25 und 27.

```text
[34e284d, 02.12.2026, ROADMAP.md]
- [ ] Event-System für Animationen und Effekte (Treffer, Tod, Level-up)

[35adc4a, 04.12.2026, docs/ROADMAP.md]
- [ ] Animationen und Effekte (Treffer, Tod, Ankündigungen) über das Event-System

[fa6edfd, 07.12.2026, docs/ROADMAP.md]
- [ ] Dezenter Ring an der Mündung, der sich beim Abfeuern kreisförmig ausdehnt und ausblendet
```

### B-10 – FPS-Anzeige, Stresstest, Web-Version `[Idee]`

Am 04.12.2026 aus der Roadmap gestrichen. Zurück im Haupttext: Abschnitt 28.

```text
[35adc4a, 04.12.2026, docs/ROADMAP.md]
- [ ] FPS-Anzeige im Debug-Modus und Stresstest mit vielen Gegnern, sobald Performance ein Thema wird
- Web-Version über pygbag und GitHub Pages
```

### B-11 – Mehrere spielbare Charaktere

Im Haupttext steht nur, dass mehrere Charaktere vorerst ausgeklammert sind (Abschnitt 21) und Charaktere Daten sind (Abschnitt 27).

```text
[34e284d, 02.12.2026, ROADMAP.md]
- Mehrere spielbare Charaktere mit eigenen Eigenschaften

[f1bddcb, 03.12.2026, docs/ROADMAP.md]
- Mehrere spielbare Charaktere (die Charakterdefinition als Daten ist ab Meilenstein 6 vorbereitet)

[35adc4a, 04.12.2026, docs/ROADMAP.md]
- Mehrere spielbare Charaktere mit eigenen Eigenschaften (vorerst ein Charakter, der aus Einzelteilen aufgebaut wird)
```

### B-12 – Frühere Fassungen einzelner Punkte

Inhaltlich im Haupttext aufgegangen, hier im alten Wortlaut.

```text
[35adc4a, 04.12.2026, docs/concept.md]
- Risiko Abwärtsspirale (beschädigt → schwächer → öfter getroffen): Gegenmittel sind Schild, Reparatur an Rastplätzen und das Balancing der Schadenschance.

[53bca09, 07.12.2026, docs/ROADMAP.md]
- Farbkonzept: Gegner und Level gedämpft, kräftige Farben für Spieler und Projektile; Gegnerprojektile in einer festen Farbe; Form und Farbe von Bit und Byte festlegen
```

## C. Aus Gesprächen geborgen

Am 09.12.2026 wurden die Chats des Projekts seit dem 30.11.2026 themenweise durchsucht (Konzept, Gegner, Waffen, Farben, Sound und Musik, Progression, Steuerung, Arbeitsweise). Ideen, Vorschläge und verworfene Zwischenstände, die nie in eine Datei kamen, stehen jetzt im Haupttext mit dem Hinweis „Aus dem Gespräch vom …“. Gespräche sind nicht wörtlich übernommen, sondern zusammengefasst. Was in Gesprächen besprochen wurde und schon im Dokument stand, ist nicht erneut aufgeführt.

- **30.11.2026:** Leuchteffekte wie Geometry Wars (Abschnitt 25); GitHub Issues mit Milestones als Alternative zur Roadmap-Datei (Anhang C).
- **02.12.2026:** kein garantierter Boss, Raumfolge wie bei den Digimon-Taschenspielen (Abschnitt 3).
- **06.12.2026:** Talentbaum, Module trainieren, mitlernende KI als eigene Leiste, freie Punkte oder feste Werte, vorhersehbarer Modulschaden, erste Version nur mit Boss und Tod (Abschnitte 3, 7, 8); `projectile_movement` für gerade und verfolgende Bahnen (Abschnitt 16); erste Farbvarianten (Abschnitt 25).
- **07.12.2026:** warm gegen kühl, Rand nach Final Fantasy XIV, Schatten für helle Level (Abschnitt 25); Musik und Soundeffekte, Rechtslage, Anbieter (Abschnitt 26); Rollenverteilung (Anhang C).
- **08.12.2026:** Werkstattablauf für Änderungen am eigenen Code (Anhang C); Kommentarregel (Teil V).
- **10.12.2026:** Umsetzung der Event Queue, Namen, Kampflog, alles erfassen (Abschnitt 27); Objekte und Systeme, Kampfregeln in `combat.py`, verworfene Elternklasse, Komponente und ECS (Abschnitt 27); Waffenschalter (Abschnitt 13); KI als ganzes Verhalten der Gegner (Abschnitt 18); sechs Entscheidungen (Teil V).
- **10.12.2026, Nachmittag:** laufende Zustände nicht melden, Replays über Eingaben; jeder Treffer zählt (Abschnitte 3, 27); Eingabe über Aktionen nach dem Command-Muster (Abschnitt 27); drei Entscheidungen (Teil V).

---

# Teil VIII – Backlog

Alles, was nicht aktuell geplant ist. Reihenfolge grob, nicht verbindlich. Ein Punkt wandert in die Roadmap des Repos, wenn er drankommt; erledigte Punkte bleiben hier mit `[Umgesetzt]` und Datum stehen. Die Inhalte sind in den Teilen I bis IV ausführlicher beschrieben.

### Später

Übernommen am 09.12.2026 aus `docs/ROADMAP.md`, Abschnitt „Später (grob, Reihenfolge offen)“, im Wortlaut.

- Maps von Hand gestalten: Boden aus Zeichen selbst zeichnen (Striche, Pipes und ähnliche Zeichen passend zur Ästhetik) statt nur zufälliges Raster; dafür die Bereiche des Testraums als erster Anwendungsfall
- Fenster frei vergrößerbar und maximierbar (unter macOS ohne in den Vollbildmodus zu wechseln)
- Hitstop: das ganze Spiel hält für Sekundenbruchteile an, nur bei besonderen Momenten (erfolgreiches Parieren, Tod eines Bosses), nicht bei normalen Treffern
- Weitere Lenkgrenzen für `Bullet`, als zusätzliche Bedingungen für `homing = False`, sobald ein Gegner sie braucht: Drehbudget in Grad (`projectile_turn_limit`), Aufhören, sobald das Ziel hinter der Kugel liegt (Winkel über 90°)
- Vorhalten: Waffe zielt beim Abschuss dorthin, wo das Ziel sein wird; nutzt `GameObject.velocity`; für Bosse und besondere Gegner
- Weitere Effekte für `on_death` und andere Ereignisse: Mine, Explosion, Projektile in alle Richtungen
- Schadensmodell: Gegner zeigen ihren Zustand in Stufen (z. B. voll, ab 1/3 Schaden erste Risse, ab 2/3 abgebrochene Ecken und bröckelige Kanten); ein vorgerendertes Bild pro Typ und Stufe. Gegner können auch angeschlagen spawnen, mit weniger als vollen Lebenspunkten
- Einschlagwinkel: Splitter um die an der getroffenen Kante gespiegelte Flugrichtung (Normale aus `collide()`); flacher Treffer gleitet nach hinten weg, senkrechter prallt zurück und streut zu beiden Seiten. Haken: Schnelle Kugeln stecken beim Erkennen schon im Gegner, die kürzeste Schiebung zeigt dann manchmal durch die falsche Kante; die Kante deshalb über die Position im vorigen Frame bestimmen
- Farbkonzept, Rest: Gegner und Level gedämpft; Farbe von Bit und Byte festlegen (Form entschieden: Bit Quadrat, Byte Fünfeck); Elementfarben für Spielerangriffe (z. B. Gift grün) im Rahmen von warm gegen kühl; eventuell umschaltbarer Farbsatz bei Farbsehschwäche. Grundlagen stehen in `docs/architecture.md`, „Farbkonzept“
- Map-Abschluss über Fortschrittsleiste, HUD, minimaler Run aus mehreren Maps
- Werte und Modifikatoren
- Ausrüstung, Inventar, Lager
- Weitere Waffen
- Verkabelung und Trigger
- Weitere Gegner
- Level aus Räumen, Wände, Sichtlinie (Line of Sight) als eigene Prüfung bei der Zielwahl, pro Waffe abschaltbar (z. B. Aura durch Wände)
- Währung, Tresor, Händler
- Schild und Modulschaden
- Fortbewegung (Antriebe, Mobilitätsmodul)
- Parieren: eigene Taste, wirkt nur auf als parierbar markierte Projektile und fängt deren Schaden ab; Zurückwerfen zum Angreifer als Erweiterung
- Minions
- Menüs und Meta-Progression

### Testraum pausiert (09.12.2026)

Nach der Einstellung `immortal`, zwei platzierten Bytes und der zentrierten Kamera wurde der Testraum zurückgestellt: Er wird weitergebaut, wenn er gebraucht wird; zuerst kommen die Kernfunktionen, als Nächstes das Event-System. Offen bleiben: Gegner, die nach dem Tod neu erscheinen (z. B. nach 5 Sekunden, mit ihren Effekten beim Tod), KI auf einer Bahn, Absicherung für `Ranger` ohne Waffe, Bereiche, Dummy-Symbol, unsterblicher Spieler im Debug-Modus. Schadenszahlen und Werte im laufenden Spiel ändern sind keine Testraum-Funktionen, sondern allgemeine Funktionen.

### Testraum und Event-System, Stand der Roadmap am 09.12.2026

Kopie des Abschnitts „Aktuell“ der Roadmap vom 09.12.2026, im Wortlaut. Er bleibt in der Roadmap; die Kopie sichert die Ideen, bevor der Umfang des Testraums neu besprochen wird.

- [ ] Testraum (Shooting Range): eigene Map mit Gegnern auf festen Bahnen, z. B. hoch und runter, um Projektilverhalten wie die Drehrate sichtbar zu prüfen
    - Steht: Map `test_range` (über `START_MAP` in `config.py` wählbar), kein Spawner ohne Gegnerliste, Gegner an festen Zellen über `place_enemies` mit `changed` pro Platzierung, KI `idle`, `Map.cell_center()`
    - [ ] Unsterbliche Gegner: Einstellung `immortal` in `ENEMY_DEFAULTS`, `take_damage` füllt das Leben wieder auf statt `die()` (nächster Schritt, Aufgabe 11 vorbereitet)
    - [ ] Gegner, die nach dem Tod an derselben Stelle neu erscheinen
    - [ ] KI, die im Kreis oder auf einer Bahn hin und her läuft
    - [ ] Absicherung: `Ranger` ohne Waffe stürzt ab (liest `weapons[0].range`)
    - [ ] Bereiche im Testraum: eine Schießecke mit Zielen in Abstand zueinander; ein Ausweichbereich, in dem Angreifer mit verschiedenen Waffen zugeschaltet werden können
    - [ ] Dummy-Zeichen: Gegner im Testraum tragen mittig das schwarz-gelbe Crashtest-Symbol (Kreis in vier Vierteln)
    - [ ] Schadenszahlen: Treffer zeigen den Schaden als Zahl am Ziel
    - [ ] Werte im laufenden Spiel ändern (Tasten im Testraum oder Debug-Modus): z. B. Anzahl der Geschosse, Schaden, Geschwindigkeit, Drehrate der Spielerwaffe erhöhen und verringern, ohne Neustart
- [ ] Event-System; darauf aufbauend Sound: Ereignisse (Treffer, Tod, Abschuss, Einschlag) lösen Soundeffekte aus
    - [ ] Soundeffekte prozedural selbst erzeugt: Wellenform (Rechteck, Sägezahn, Rauschen), Hüllkurve und Tonhöhenverlauf mit `numpy`, abgespielt über `pygame.mixer.Sound`; die Parameter stehen als Einträge in `game/data/` wie Waffen und Animationen. Jeder Sound ist dadurch eigen und kostenlos
    - [ ] Musik: vorhandene KI-Prototypen selbst bearbeiten, auf Taktgrenzen schneiden (ein Takt in 4/4 = 4 × 60 / BPM Sekunden), in Intro und Loop-Teil trennen, eigene Spuren ergänzen; reine KI-Ausgabe ist nicht urheberrechtlich geschützt, erst die eigene Bearbeitung. Später eventuell einfache Chiptune-Spuren prozedural

### Event-System, Stand der Roadmap am 10.12.2026

Die Roadmap wurde am 10.12.2026 mehrmals umformuliert, ohne die Fassungen vorher hierher zu übernehmen. Nachgetragen im Wortlaut.

Morgens (Stand vom 09.12.2026):

```text
- [ ] Event-System als Grundlage für alles, was auf Ereignisse im Spiel reagiert (Sound, Statistiken, Trigger der Verkabelung, Fortschrittsleiste, Kampflog)
  - [ ] Bus in `game/systems/events.py`: `subscribe(typ, funktion)` meldet einen Zuhörer an, `emit(typ, daten)` legt eine Meldung in die Warteschlange, `process()` arbeitet sie ab; Aufruf einmal pro Logikschritt direkt nach `check_hits()`; Meldungen, die beim Abarbeiten entstehen, kommen in den nächsten Schritt
  - [ ] Erste Ereignisse, gemeldet aus den Methoden mit den Regeln: Treffer aus `take_damage()` (Ziel, Schaden, Quelle, verbleibendes Leben), Tod aus `die()`, Auffüllen bei unsterblichen Gegnern, Schuss aus `Weapon.fire()`
  - [ ] Erster Zuhörer: Kampflog, zeigt im Debug-Modus die letzten Meldungen am Bildschirmrand
  - Regeln bleiben in ihren Methoden, der Bus meldet nur; Sound, Statistik und Trigger kommen später als weitere Zuhörer dazu
```

Am Nachmittag, vor der Neuordnung:

```text
- [ ] Event-System als Grundlage für alles, was auf Ereignisse im Spiel reagiert (Sound, Statistiken, Trigger der Verkabelung, Fortschrittsleiste, Kampflog)
  - [ ] Weitere Ereignisse nach den Regeln in `docs/architecture.md` (Abschnitt Ereignisse): Schuss aus `Weapon.fire()`, Erscheinen eines Gegners in `Enemy.__init__`, ablaufende Geschosse; Gegner und Spieler melden Treffer, ignorierte Treffer, Heilung, Auffüllen und Tod schon
  - [ ] Laufende Ereignisse (Bewegung, Zielen) hinter einem Schalter in `config.py`, standardmäßig aus
  - [ ] Kampflog (`game/systems/combat_log.py`) zusätzlich im Debug-Modus am Bildschirmrand anzeigen; im Terminal läuft er schon
  - Regeln bleiben in ihren Methoden, der Bus meldet nur; Sound, Statistik und Trigger kommen später als weitere Zuhörer dazu
```

---

# Anhang A – Einrichtung und Start

### Voraussetzungen

- [uv](https://docs.astral.sh/uv/)
- Python 3.13 (installiert uv bei Bedarf automatisch, siehe `.python-version`)

### Einrichten und starten

```bash
git clone https://github.com/lokthok/bit-survivors.git
cd bit-survivors
uv sync
uv run main.py
```

`uv sync` legt die virtuelle Umgebung `.venv/` an und installiert die Abhängigkeiten in genau den Versionen aus `uv.lock`. Das Spiel immer vom Projektordner aus starten, weil die Imports vom Projektordner ausgehen.

Rauchtest nach jedem Umbau: `uv run python tests/smoke_test.py`.

Welche Map beim Start geladen wird (normale Map oder Testraum), steht in `START_MAP` in `game/config.py`.

### Steuerung

|Taste|Aktion|
|---|---|
|W A S D|Bewegen, auch diagonal|
|E|Waffensysteme ein- und ausschalten|
|Q|nur im Debug-Modus: Spieler heilen|

Gefeuert wird automatisch.

### Lokaler Befehl `runbs`

`runbs` startet das Spiel von überall aus. Der Befehl gilt nur auf dem eigenen Rechner und steht deshalb nicht in `dotfiles`, sondern in `~/.zshrc.local`.

Einen eventuell vorhandenen alten `runbs`-Alias entfernen, den neuen anhängen und laden:

```bash
sed -i '' '/alias runbs=/d' ~/.zshrc.local
echo "alias runbs='(cd ~/codeforge/github/lokthok/bit-survivors && uv run main.py)'" >> ~/.zshrc.local
source ~/.zshrc.local
```

Die Klammern starten das Spiel in einer Subshell. Das aktuelle Terminal bleibt dadurch im bisherigen Ordner.

---

# Anhang C – Arbeitsweise

Wie am Projekt gearbeitet wird, soweit es nicht in den Vorlagen im Repo steht (`docs/prompt_task_template.md` für Aufgaben).

### Wo was steht

- **Gesamtdokumentation (dieses Dokument, seit 11.12.2026 `docs/game_documentation.md` im Repo; die Fassung in Obsidian ist nicht mehr maßgeblich):** vollständige Wissensquelle mit Ideen, Entscheidungen, Backlog, technischem Stand, Archiv und Protokoll.
- **`docs/architecture.md`:** nur Regeln und Gestaltungsprinzipien für den Code, die sich aus dem Code allein nicht ablesen lassen.
- **`docs/ROADMAP.md`:** nur das nächste Teilziel. Es wird aus dem Backlog dieses Dokuments ausgewählt; dafür wird das Dokument hereingegeben und danach wieder weggenommen.
- **`docs/prompt_task_template.md`:** Aufbau einer Programmieraufgabe nach dem EVA-Prinzip (Eingabe, Verarbeitung, Ausgabe), seit 08.12.2026.
- **`docs/prompt_report_template.md`:** seit 09.12.2026 nur ein Verweis auf die Vorlagen und den Skill `berichte-schreiben` im Repo ibzn-berichte. Die frühere Fassung (eigener Tätigkeitsbericht mit Komponente, durchgeführten Arbeiten und nächsten Schritten) wurde nie verwendet und steht in der Git-Historie.
- **Grundsatz für Anweisungen an Claude:** wenige Verbote, stattdessen das gewünschte Verhalten beschreiben; viele Verbote erzeugen Konflikte und verschlechtern die Arbeit. Informationen getrennt halten und nur hereingeben, was für den aktuellen Schritt gebraucht wird.
- **Tagesberichte:** im Repo ibzn-berichte, für den Tagesablauf; dieses Dokument hält die Entwicklung des Projekts fest, nicht den einzelnen Tag.

### Werkstattablauf für Änderungen am eigenen Code (08.12.2026)

Aus dem Gespräch vom 08.12.2026, nachdem ein fester Ablauf für Änderungen am eigenen Code fehlte:

1. **Zeichnung lesen:** Was soll am Ende anders sein? Ein prüfbarer Satz, kein Code.
2. **Rohmaterial ansehen:** Welche Daten gibt es schon, und wie sind sie aufgebaut? Datei öffnen oder `print`.
3. **Einspannen:** Wann muss es passieren (einmal beim Start, jeden Frame, bei einem Ereignis), und wer hat dann alles, was gebraucht wird?
4. **Anreißen:** den Plan als Kommentar an die Stelle schreiben.
5. **Grob drehen:** jede Kommentarzeile in Code übersetzen, eine nach der anderen, nach jeder Zeile starten.
6. **Messen:** Ist das Ziel aus Schritt 1 erreicht? Wenn nicht, zurück zu 5.
7. **Feindrehen:** Steht dieselbe Rechnung woanders? Gehört die Frage zu einem anderen Objekt? Sagen die Namen, was die Dinge sind? Wenn ja, auslagern und wieder messen.
8. **Oberfläche:** Kommentare, Leerzeilen, Doku, `print` wieder raus.

### Wer den Code schreibt (09.12.2026)

Standard ist, dass René den Code selbst schreibt und Claude ihn mit Aufgaben, Fragen und kleinen Gerüsten anleitet. Bittet René Claude, etwas selbst umzusetzen, schreibt Claude den Code direkt in die Dateien, ohne Begründung und ohne Rückfrage, und erklärt danach kurz, was geändert wurde. Danach gilt wieder der Standard. Es gibt keinen Bereich, der fest einem von beiden gehört. Steht so auch in den Anweisungen des Claude-Projekts. Ersetzt die Rollenverteilung vom 07.12.2026 (Teil VII, A-010).

### Quellen

- Glenn Fiedler: „Fix Your Timestep!“, https://gafferongames.com/post/fix_your_timestep/ – fester Zeitschritt, Zeitvorrat, „spiral of death“, Interpolation; Wiederholbarkeit als Grund für feste Schritte.
- Robert Nystrom: _Game Programming Patterns_, Kapitel „Game Loop“, „Observer“ und „Event Queue“, https://gameprogrammingpatterns.com/ – Spielschleife, Event Bus, Warteschlange.
- Factorio-Forum, „Why are 60 UPS = 1s?“, https://forums.factorio.com/viewtopic.php?p=366360 und Folgebeiträge – Gegenbeispiel für Logik in festen Schritten von 1/60 s.

### Weitere Ideen zur Arbeitsweise

- `[Idee]` GitHub Issues mit Milestones statt einer Roadmap-Datei: ein Issue pro Vorhaben, Commits schließen Issues automatisch. Für den Anfang zu viel Verwaltung (Gespräch vom 30.11.2026).

---

# Anhang B – Änderungsprotokoll

Neue Einträge kommen unten dazu.

### Bis 08.12.2026

Kein Protokoll. Bis zum 04.12.2026 lag das Konzept im Repo bit-survivors (`docs/concept.md`, `decisions.md`, `enemies.md`, `weapons.md`, `class-diagrams.md`, entfernt in Commit 35adc4a); die Entwicklung ist dort in der Git-Historie nachvollziehbar. Danach wurde es in diesem Dokument außerhalb des Repos zusammengeführt und fortgeführt.

### 09.12.2026 – Besprechung: Gesamtdokumentation, Roadmap und Code abgeglichen

**Anlass:** Abgleich der Gesamtdokumentation (Stand 06.12.2026) mit Code, `docs/architecture.md`, `README.md`, `docs/ROADMAP.md` und den Commits vom 04. bis 08.12.2026.

**Entscheidungen:**

- Die Gesamtdokumentation bleibt außerhalb des Repos und nimmt alles Geplante auf; `docs/architecture.md` beschreibt nur den Ist-Zustand.
- Byte ist ein Fünfeck (endgültig).
- Byte-Kugel: Drehrate 60 °/s, Lenkzeit 0,5 s sind entschieden, aber vorläufig; Balancing kommt später.
- Trefferblitz: Farbtausch gilt, weiß mit 80 % ist verworfen.
- Alles geglättet; der Pixelmodus ist verworfen, bleibt aber im Code für mögliche Effekte.
- Nichts geht verloren: Archiv (Teil VII), Änderungsprotokoll (Anhang B), Datum an Entscheidungen, maschinelle Prüfung jeder neuen Fassung.

**Geändert:**

- Status nachgezogen: Byte, Effekte beim Tod, Trefferblitz, Todesanimation, Einschlag, Drehrate mit Lenkzeit, Lebensdauer mit Auflösen sind `[Umgesetzt]`; Waffennamen `enemy_wave`, `enemy_rifle`.
- Teil IV neu: Ist-Zustand entfernt (verweist auf `docs/architecture.md`), neu sind Darstellung und Effekte, Sound und Musik, Weitere technische Vorhaben; Geplante Architektur und Ziel-Klassendiagramm bleiben.
- Aus der Roadmap übernommen: Schadensmodell, Einschlagwinkel, Vorhalten, weitere Lenkgrenzen, Hitstop, Fenstergröße, Maps von Hand gestalten, Sound und Musik.
- Teil V: dreizehn neue Entscheidungen mit Datum, „Optik: glatter Spieler in einer pixeligen Welt“ ersetzt durch „Alles geglättet“.
- Pflegeregeln am Anfang, Teil VII Archiv, Anhang B Änderungsprotokoll.
- Aus der Git-Historie geborgen und als `[Idee]` zurück im Haupttext: feste Gegnerzahl pro Map, Spielzustände und HUD, Levelthemen, Lebensbalken über Gegnern, Laserstrahl-Ablauf, Slime-Hüpfen, Mündungsring, Effekte über das Event-System, FPS-Anzeige und Stresstest, Web-Version.

**Archiviert:** A-001 bis A-008. **Geborgen:** B-01 bis B-12.

**Im Repo geändert (gleicher Tag):** `docs/architecture.md` (Maps, Start und Testraum; Gegnerbilder pro Aussehen; KI-Arten), `README.md` (Roguelike mit Extraction, aktive Fähigkeiten, Zugriffsebene, Stand, Steuerung, Projektstruktur), `docs/ROADMAP.md` (Form von Bit und Byte entschieden).

**Offen:** Was jetzt und was später in den Testraum kommt (eigene Besprechung).

### 09.12.2026 – Backlog aus dem Repo genommen

**Anlass:** Zu viel Planung im Arbeitskontext; die Roadmap soll nur den aktuellen Plan enthalten.

**Entscheidungen:**

- Die Roadmap im Repo enthält nur noch „Aktuell“. Der Abschnitt „Später“ steht als Backlog in diesem Dokument (Teil VIII) und ist aus der Roadmap entfernt.
- Claude liest dieses Dokument nur, wenn es ausdrücklich angehängt oder genannt wird.

**Geändert:** Pflegeregel 7, Teil VIII Backlog (Später im Wortlaut, dazu eine Kopie von „Aktuell“), zwei Entscheidungen in Teil V („Allgemeine Struktur ab dem ersten Fall“, bisher nur als Grundsatz in der Roadmap; „Backlog außerhalb des Repos“). Abgleich: Jeder Punkt aus „Später“ ist auch in den Teilen I bis IV beschrieben; „Menüs“ steht nur im Backlog.

**Im Repo geändert:** `docs/ROADMAP.md`, Abschnitt „Später“ entfernt, Verweis auf den Backlog ergänzt.

### 09.12.2026 – Vollständigkeit geprüft, technischer Stand übernommen

**Anlass:** Vor dem Kürzen von `docs/architecture.md` sicherstellen, dass die Gesamtdokumentation alle Informationen enthält.

**Geprüft:**

- Git-Historie aller `.md`-Dateien im Repo seit 24.11.2026 (siehe Teil VII, B).
- Roadmap: „Später“ und „Aktuell“ vollständig im Backlog (Teil VIII).
- Tagesberichte 24.11. bis 08.12.2026, Code-Kommentare, Commit-Nachrichten.
- Nicht systematisch geprüft: die einzelnen Chats; Stichproben ohne neue Funde.

**Geändert:**

- Abschnitt 30 „Technischer Stand“: `docs/architecture.md` vom 09.12.2026 vollständig im Wortlaut.
- Kopf, Inhalt und Einleitung zu Teil IV: Die ausführliche Referenz ist jetzt dieses Dokument (alte Fassung: A-009).
- Aus den Tagesberichten ergänzt: verworfenes Box-Drawing-Raster (01.12.), verworfene Lenkung nach Zahl der Nachjustierungen (06.12.).

**Archiviert:** A-009.

### 09.12.2026 – Chats durchsucht

**Anlass:** Prüfen, ob Ideen nur in Gesprächen standen und nie in eine Datei kamen.

**Geprüft:** Chats des Projekts seit dem 30.11.2026, themenweise (Konzept, Gegner, Waffen, Farben, Sound und Musik, Progression, Steuerung, Arbeitsweise). Ältere Chats aus der Zeit mit C++ und OpenGL und zu Asteroids sind nicht durchsucht.

**Ergänzt:**

- Teil I: Talentbaum, Module trainieren, mitlernende KI als eigene Leiste, verworfener Gedanke „kein garantierter Boss“, vorhersehbarer Modulschaden, erste Version nur mit Boss und Tod, offene Frage zu freien Punkten.
- Teil III: verworfene `projectile_movement`-Planung für gerade und verfolgende Bahnen.
- Teil IV: Entwicklung des Farbkonzepts mit allen verworfenen Varianten und der Idee des Rands nach Final Fantasy XIV; geprüfte Wege für Musik und Soundeffekte.
- Teil V: Kommentarregel (08.12.2026).
- Teil VII, C: Übersicht der Funde aus Gesprächen.
- Anhang C: Arbeitsweise (wo was steht, Werkstattablauf, Rollenverteilung).

**Archiviert:** nichts, nur Ergänzungen.

### 09.12.2026 – Berichtsvorlage und Stand-Angaben

**Entscheidungen:**

- `docs/prompt_report_template.md` ist nur noch ein Verweis auf die Vorlagen und den Skill im Repo ibzn-berichte.
- Anweisungen an Claude beschreiben das gewünschte Verhalten statt Verbote aufzuzählen; Informationen werden getrennt gehalten und nur nach Bedarf hereingegeben.
- Stand-Angaben sind Momentaufnahmen; ein älterer Stand wird bei Gelegenheit nachgezogen.

**Geändert:** Pflegeregel 8, Anhang C „Wo was steht“ ergänzt.

**Im Repo geändert:** `docs/prompt_report_template.md` (Verweis), `docs/architecture.md` (Einleitung als Beschreibung des gewünschten Vorgehens statt als Verbotsliste).

### 09.12.2026 – Wer den Code schreibt, Roadmap nur Testraum

**Entscheidungen:**

- Standard: René schreibt den Code selbst, Claude leitet an. Auf Renés Bitte setzt Claude ohne Begründung und ohne Rückfrage selbst um und erklärt danach kurz. Kein Bereich gehört fest einem von beiden.
- Die Roadmap enthält nur den Testraum. Event-System und Sound stehen im Backlog (Teil VIII, Abschnitt 26).

**Geändert:** Anhang C „Wer den Code schreibt“ statt „Rollenverteilung“.

**Archiviert:** A-010.

**Außerhalb dieses Dokuments geändert:** Anweisungen und Beschreibung des Claude-Projekts (Regel zum Code), `docs/ROADMAP.md` (nur Testraum), `docs/architecture.md` (Raster pixelgenau statt „alles geglättet“).

### 09.12.2026 – Testraum pausiert, nächstes Teilziel Event-System

**Entscheidungen:**

- Testraum zurückgestellt bis zum Bedarf; die offenen Punkte stehen im Backlog (Teil VIII).
- Nächstes Teilziel ist das Event-System, als Grundlage für alles, was auf Ereignisse reagiert, nicht nur für Sound.
- Schadenszahlen und Werte im laufenden Spiel ändern sind allgemeine Funktionen, keine Testraum-Funktionen.

**Ergänzt:** Kampflog als Idee und der Grundsatz zum Event-System (Abschnitt 27), Testraum-Stand im Backlog. Neu im Testraum seit dem Morgen: unsterblicher Spieler im Debug-Modus, Gegner, die nach 5 Sekunden neu erscheinen.

**Im Repo geändert:** `docs/ROADMAP.md` enthält nur noch das Event-System.

### 09.12.2026 – Event Bus und fester Zeitschritt

**Anlass:** Besprechung zum Event-System; dabei zeigte sich, dass Timing und Ketten an der Bildrate hängen.

**Entscheidungen:**

- Event Bus: Regeln direkt in einer Methode, Reaktionen und Trigger über den Bus; Warteschlange im selben Logikschritt, neu entstehende Ereignisse in der nächsten Runde; Trigger mit Abklingzeit in Sekunden.
- Fester Zeitschritt mit `LOGIC_RATE` = 120, Interpolation beim Zeichnen, Obergrenze für Schritte pro Bild.
- Werte in Sekunden, nie in Schritten, damit der Takt änderbar bleibt.
- Wiederholbarkeit als Ziel: Replays, wiederholbare Tests, Mehrspieler möglich halten; Zufall der Logik mit festem Startwert, optischer Zufall getrennt.
- Reihenfolge in der Roadmap: fester Zeitschritt, Wiederholbarkeit, Interpolation, dann Event-System.

**Geändert:** Abschnitt 27 (Ereignisse präzisiert, neu „Spielschleife und Zeit“), Teil V (zwei Entscheidungen, Hinweis an „Event Bus mit Warteschlange“), Anhang C (Quellen).

**Archiviert:** A-011.

**Nicht geändert:** `docs/architecture.md`. Die Regeln dazu (Logik nur mit fester Schrittlänge, Werte in Sekunden, Zufall der Logik aus dem Generator mit Startwert, interpoliertes Zeichnen) kommen hinein, wenn der feste Zeitschritt im Code steht.

### 09.12.2026 – Tagesende

**Umgesetzt:** fester Zeitschritt, getrennter Zufall, interpoliertes Zeichnen (Position und Drehung des Spielers); Abschnitt 27 „Spielschleife und Zeit“ auf `[Umgesetzt]` gesetzt.

**Ergänzt:** Idee „Teleport ohne Interpolation“ (Abschnitt 27).

**Archiviert:** A-012.

**Stand:** Nächstes Teilziel ist das Event-System; die Schritte stehen in `docs/ROADMAP.md`.

### 10.12.2026 – Event-System umgesetzt, Besprechung zu Objekten, Systemen und KI

**Anlass:** Aufbau der Event Queue; dabei fiel auf, dass die Regel für Schaden doppelt im Code steht, und dass die Regel zur KI in `docs/architecture.md` nicht zwischen Spieler und Gegner unterscheidet.

**Umgesetzt:** Event Queue in `game/systems/events.py` (`add_event`, `add_subscriber`, `call_subscribers`), eingebunden nach `check_hits()`; Meldungen `hit`, `hit_ignored`, `healed`, `refilled`, `died`, `fired`, `spawned`, `expired`; `Player.die()`; Kampflog im Terminal (`combat_log.py`); `PRINT_EVENTS` in `config.py`.

**Entscheidungen:**

- Meldung als Tupel aus Typ und Dictionary.
- Funktionen heißen nach dem, was sie tun.
- Alles erfassen, die Zuhörer entscheiden über die Anzeige; laufende Zustände nur hinter einem Schalter.
- Das Spiel ist vollständig Englisch, die Dokumentation Deutsch.
- Kampfregeln als Funktionen in `combat.py` über Attribute; Elternklasse, Komponente `Health` und vollständiges ECS verworfen.
- KI bestimmt das ganze Verhalten der Gegner, auch den Angriff; die Waffen des Spielers bleiben autonom und bekommen einen Schalter.

**Geändert:** Kopf (Stand), Abschnitt 13 (Waffenschalter), Abschnitt 18 (KI), Abschnitt 27 (Umsetzung der Ereignisse; neu „Objekte, Systeme und Kampfregeln“), Teil V (sechs Entscheidungen), Teil VII, C, Teil VIII (Roadmap-Stände vom 10.12.2026).

**Archiviert:** A-013.

**Im Repo geändert (gleicher Tag):** `docs/architecture.md` (neuer Abschnitt Ereignisse, Sprachregel, KI und Waffen nach Spieler und Gegner getrennt), `docs/ROADMAP.md` (verbleibende Schritte des Event-Systems, danach Kampfregeln in `combat.py`, Waffenschalter, Angriffe der Gegner über die KI; Reihenfolge noch abzustimmen), `README.md` (Regeln als Kommentar, „Was das Spiel kann“).

**Nicht nachgezogen:** Abschnitt 30 „Technischer Stand“ (Momentaufnahme vom 09.12.2026, Pflegeregel 8) und das Ziel-Klassendiagramm in Abschnitt 29, das noch `EventBus` mit `subscribe`, `emit` und `process` zeigt.

**Offen:** Reihenfolge der Roadmap nach dem Event-System.

### 10.12.2026 – Nachmittag und Tagesende

**Umgesetzt:** Kampflog im Spiel (Box mit fester Größe aus `config.py`, halbtransparenter Hintergrund), Schalter für den Reichweitenring im Debug-Modus, `LOG_RAW_EVENTS` (vorher `PRINT_EVENTS`), Meldungen `target_selected` und `weapons_switched`, Kampfregeln als Funktionen in `systems/combat.py`, Waffenschalter auf Taste E; Unverwundbarkeit nach Treffern und `hit_ignored` entfernt.

**Entscheidungen:**

- Laufende Zustände werden nicht gemeldet; Replays über aufgezeichnete Eingaben.
- Jeder Treffer zählt, keine Unverwundbarkeit nach Treffern.
- Tastenbelegung über Aktionen nach dem Command-Muster (geplant, nächste Aufgabe).

**Geändert:** Abschnitt 3 (Lebenspunkte), 12 (Schaden über Funktion), 13 (Waffenschalter umgesetzt), 27 (Nachträge zu den Ereignissen, Kampfregeln umgesetzt, neu „Eingabe über Aktionen“), Teil V (drei Entscheidungen, Nachträge an drei bestehenden), Teil VII, C, Anhang A (Taste E).

**Archiviert:** A-014 bis A-016.

**Im Repo geändert (gleicher Tag):** `docs/architecture.md` (Objekte und Systeme, Kampfregeln an einer Stelle, Trefferablauf, laufende Zustände nicht melden), `docs/ROADMAP.md` (Aktuell: Tastenbelegung über Aktionen; danach Angriffe der Gegner über die KI), `README.md` (jeder Treffer zählt, Taste E).

**Nicht nachgezogen:** Abschnitt 30 „Technischer Stand“ und das Ziel-Klassendiagramm in Abschnitt 29.

### 11.12.2026 – Gesamtdokumentation ins Repo

**Anlass:** Besprechung zur Arbeitsweise; das Dokument liegt jetzt als `docs/game_documentation.md` im Repo.

**Entscheidungen:**

- Gesamtdokumentation im Repo, wird committet; die Fassung in Obsidian ist nicht mehr maßgeblich.
- Claude liest das Dokument nur auf ausdrückliche Bitte oder beim Tagesabschluss, dann nur die betroffenen Stellen, und pflegt es beim Tagesabschluss.

**Geändert:** Kopf, Pflegeregel 7, Teil V („Gesamtdokumentation außerhalb des Repos“ verworfen, Nachtrag an „Backlog außerhalb des Repos“, neu „Gesamtdokumentation im Repo“), Anhang C („Wo was steht“).

**Archiviert:** A-017 bis A-019.

**Außerhalb dieses Dokuments geändert:** Anweisungen des Claude-Projekts (Pflege der `.md`-Dateien, Regeln für dieses Dokument, Berichte-Repo lokal, Tagesabschluss).
