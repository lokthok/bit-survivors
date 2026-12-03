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

*Ersetzt durch „Build aus Ausrüstung, Run als Prüfung“ (siehe unten).*

## Dokumentation im Repo statt GitHub-Wiki

Dokumentation liegt in `docs/` und wird zusammen mit dem Code versioniert. Ein GitHub-Wiki wäre ein separates Repository; Code- und Doku-Änderungen ließen sich nicht im selben Commit festhalten.

## Kollision: Kreise gegen achsenparallele Formen

Spieler und Projektile sind Kreise, Gegner haben eigene Formen, drehen sich aber nicht. Geprüft wird nur „Kreis gegen Form“, jede Formklasse bringt dafür eine Methode mit. Das hält die Kollision einfach und trotzdem 1:1 zur Grafik, ohne einen allgemeinen Test für beliebige Polygone zu brauchen.

## Gerundete Zeichenpositionen und VSync

Weltpositionen bleiben Floats, gezeichnet wird bei gerundeter Position plus gerundetem Kamera-Offset. Werden Objekte unterschiedlich auf Pixel gebracht (abgeschnitten im `Rect`, ungerundet im Polygon), zittern sie gegeneinander. VSync mit `pygame.SCALED` und ohne festes Bildratenlimit verhindert Reißen auf Monitoren mit mehr als 60 Hz.

## Build aus Ausrüstung, Run als Prüfung

Der Build entsteht zwischen den Runs aus dauerhafter Ausrüstung (Vorbild Path of Exile), nicht zufällig während eines Runs. Bei Vampire Survivors und ähnlichen Spielen lässt sich der Zufall über Rerolls und Bannen ohnehin aushebeln, und am Ende geht es nur noch ums Hochziehen von Werten. Ein Run führt durch ein Level aus kurzen Räumen mit Abzweigungen, unterwegs gefundene Beute ist erst nach dem Run nutzbar und beim Tod verloren (Extraction). Stärker wird der Spieler zwischen den Runs. Details: [concept.md](concept.md).

## Verkabelung als Kernmechanik

Module werden auf einer Platine verkabelt, Trigger verbinden Ereignisse mit Wirkungen. Das übernimmt die Kombinationsvielfalt der Trigger-Systeme aus Path of Exile in reduziertem Umfang und passt zum Thema. Endlosschleifen sind erlaubt.

## Komposition statt Vererbung für Spieler und Charaktere

`Player` ist eine Hülle, Charaktere sind Daten, austauschbares Verhalten (Antrieb, Mobilitätsmodul, Form) läuft über das Strategy-Muster. Charaktere unterscheiden sich überwiegend in Werten, nicht im Verhalten. Unterklassen pro Charakter würden gleiche Methoden wiederholen, und Kombinationen (z. B. Ketten mit Enterhaken) ließen sich über Vererbung nicht abbilden.

## Waffen hinter einer gemeinsamen Schnittstelle

Der Spieler hält eine Liste von Waffen und ruft bei jeder dieselbe Methode auf. Neue Waffentypen ändern dadurch weder `Player` noch den Game Loop. Die Zielauswahl sortiert die Gegner in Reichweite, damit zusätzliche Projektile weitere Ziele treffen statt zweimal dasselbe.

## Grundwerte und Modifikatoren

Konstanten sind Grundwerte und bleiben unverändert. Endwerte entstehen aus Grundwert und Modifikatoren aus Ausrüstung, Modulschaden und Meta-Progression. Damit der spätere Umbau auf eine Stelle beschränkt bleibt, werden Konstanten schon jetzt nur in `__init__` gelesen.

## Event Bus mit Warteschlange

Ereignisse laufen über einen zentralen Event Bus, Trigger melden sich dort an. Ausgelöste Ereignisse werden erst im nächsten Frame verarbeitet. Trigger-Schleifen führen dadurch nicht zu unendlicher Rekursion, sondern feuern einmal pro Frame und lassen sich über Abklingzeiten begrenzen.

## Angekündigte Angriffe statt Kontaktschaden

Gegner verursachen standardmäßig keinen Kontaktschaden, sondern greifen mit angekündigten Angriffen an. Jeder Treffer soll spürbar sein (keine Regeneration, Modulschaden). Das funktioniert nur, wenn Treffer vermeidbar sind. Kontaktschaden bleibt als Eigenschaft einzelner Gegnertypen erhalten.

## Fortschrittsleiste statt Erfahrungspunkte

Ohne Machtzuwachs im Run haben Erfahrungspunkte keine Funktion. Die Leiste zeigt stattdessen den Fortschritt der Map (Kills, Zeit) und gibt bei 100 % den Ausgang frei.

## Keine Energie für die Bewegung im Level

Geplant war eine Energie, die das Freischalten neuer Räume kostet und gerade für den direkten Weg zum Boss reicht. Das Erkunden hat aber schon einen Preis: Lebenspunkte regenerieren nicht, und jeder zusätzliche Kampfraum kann Lebenspunkte und Module kosten. Die Energie hätte außerdem ein eigenes Run-Ende bei leerer Energie gebraucht, samt Regeln gegen absichtliches Verhungern als Farmstrategie. Stattdessen ist der Hauptweg immer offen, und optionale Räume werden mit Schlüsselkarten geöffnet. Ob das Level als Knotenkarte oder als Räume mit Türen dargestellt wird, ist davon unabhängig und wird in Meilenstein 10 entschieden.

## Formen als Komposition

Gegner erben nicht von einer Formklasse, sondern halten ihre Form als Objekt (`self.shape`). Würde `Enemy` von `RectangleShape` erben, wäre jeder Gegner ein Rechteck; Kreise, Sechsecke oder Formen mit weggebrochenen Ecken ließen sich nur über Mehrfachvererbung abbilden, deren `__init__`-Verkettung fehleranfällig ist. Formen kennen keine Position und bekommen sie beim Aufruf übergeben.

## Spieler: Sechseck mit Inkreis als Hitbox

Der Spieler wird als Sechseck gezeichnet. Die Form ist gleichmäßig, hat gerade Kanten und eine Spitze, die die Blickrichtung zeigt, und passt zu jedem Antrieb. Die Hitbox ist der Inkreis: Er dreht sich nicht mit, ist kleiner als die Grafik und fühlt sich deshalb fair an. Die Hitbox ist unabhängig von Skin und Antrieb, damit die Optik keinen spielerischen Vorteil bringt. Gegner bekommen dagegen exakte Hitboxen.

## Optik: glatter Spieler in einer pixeligen Welt

Der Spieler wird geglättet gezeichnet, Gegner und Welt bleiben pixelig. Das ist Teil des Themas: Der Spieler ist ein modernes Programm, das in ein altes, verfallenes Netz eindringt (ähnlich dem alten Netz hinter der Black Wall in Cyberpunk). Der Kontrast macht den Spieler zudem jederzeit gut erkennbar.

## Lebensanzeige im Sechseck des Spielers

Die Lebenspunkte werden im Sechseck des Spielers angezeigt statt in einer Leiste, die mitschwebt. Weil der Spieler in jede Richtung schauen und fahren kann, gibt es um ihn herum keine Stelle, an der eine schwebende Leiste nicht irgendwann im Weg wäre. Die Anzeige besteht aus fünf Segmenten: vier Segmenten an den grauen Kanten und einem Kreis in der Mitte, der als letztes verloren geht. Die Segmente halten zum Rand des Spielers, zueinander und zum Kreis denselben Abstand und sind innen rund um den Kreis ausgeschnitten. Sie richten sich nach dem Anteil `health / max_health` und nicht nach festen Lebenspunkten, damit die Anzeige auch dann stimmt, wenn Modifikatoren den Höchstwert verändern. Ein Segment geht erst verloren, wenn seine Lebenspunkte vollständig weg sind (Aufrunden). Leere Segmente haben eine dunklere Fläche als der Körper und einen Rand, der dunkler ist als der des Spielers; sie wirken dadurch wie leere Fächer. Die Segmente geben dem Sechseck außerdem Struktur und lassen sich später für Schild und Zustände nutzen.

## Spieler aus gefüllten Flächen statt dicker Linien

pygame zeichnet dicke Linien als einzelne Rechtecke, die an Ecken nicht sauber aufeinandertreffen. Ränder entstehen deshalb aus zwei gefüllten Flächen: die Form voll in der Randfarbe, darüber dieselbe Form um die Linienbreite eingerückt in der Flächenfarbe. Sprites wurden verworfen: Der Spieler dreht sich stufenlos, ein gedrehtes Bild wird neu abgetastet und verliert die Schärfe, die das Supersampling bringt, und jede Kombination aus vollen und leeren Segmenten bräuchte eigene Ebenen. Die Größe des Spielers hängt an `PLAYER_RADIUS` und den davon abgeleiteten Konstanten; Radius 20 war für die Segmente zu klein, 40 zu groß, 30 ist der aktuelle Wert.

## Eingelassener Bügel statt schwebender Richtungsanzeige

Ein orangefarbener Bügel auf dem Rand und eine schwebende Anzeige davor waren zu aufdringlich; helle, blaue und bronzefarbene Bügel passten nicht. Stattdessen ist der Bügel als dunkle Aussparung in den Rand eingelassen, darin sitzt eine schmale orangefarbene Leiste. Orange kommt damit nur noch an einer Stelle vor und zeigt die Blickrichtung. Die Enden von Bügel und Leiste zeigen verlängert auf die Mitte des Sechsecks.
