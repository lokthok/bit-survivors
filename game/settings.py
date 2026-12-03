from pathlib import Path

# Grundwerte. Werden nur in __init__ gelesen und nie verändert.
# Zeiten in Sekunden, Strecken in Pixeln, Geschwindigkeiten in Pixeln pro Sekunde.


# Bildschirm
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
LINE_WIDTH = 2


# Spielfeld und Kamera
CELL_SIZE = 32
MAP_WIDTH = CELL_SIZE * 100
MAP_HEIGHT = CELL_SIZE * 50
CAMERA_MARGIN = 50
MAP_BORDER_COLOR = (30, 150, 255)


# Hintergrundraster
GRID_SEED = 0
GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"

# Variante "Weltraum"
# GRID_CHARS = [" ", ".", ",", "'", "`", "+"]
# GRID_WEIGHTS = [40, 8, 4, 3, 2, 1]
# GRID_COLOR = (40, 40, 50)
# GRID_FONT_SIZE = 18

# Variante "Technisch"
# GRID_CHARS = [" ", "+", "-", "|", ":", "0", "1"]
# GRID_WEIGHTS = [60, 6, 3, 3, 2, 1, 1]
# GRID_COLOR = (30, 45, 60)
# GRID_FONT_SIZE = 16

# Variante "Speicherauszug"
GRID_CHARS = [" ", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "x"]
GRID_WEIGHTS = [70, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1]
GRID_COLOR = (25, 50, 35)
GRID_FONT_SIZE = 14


# Spieler
PLAYER_RADIUS = 20
PLAYER_SPEED = 200
PLAYER_COLOR = (70, 130, 180)          # Füllung, steelblue
PLAYER_BORDER_COLOR = (152, 245, 255)  # vordere Kanten, cadetblue1
PLAYER_BACK_COLOR = (255, 255, 200)    # hintere Kante


# Rifle (Standardwaffe)
RIFLE_COOLDOWN = 1.5
RIFLE_DAMAGE = 1
RIFLE_RANGE = 300
RIFLE_PROJECTILE_COUNT = 3


# Bullet (Projektil der Rifle)
BULLET_RADIUS = 5
BULLET_SPEED = 500


# Bit
BIT_SIZE = 30
BIT_SPEED = 100
BIT_COLOR = (110, 80, 110)             # Füllung, plum 50 % dunkler
BIT_BORDER_COLOR = (221, 160, 221)     # Rand, plum


# Spawner
SPAWN_DISTANCE = 1200
SPAWN_INTERVAL = 1.0
