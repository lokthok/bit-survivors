from pathlib import Path


SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
PLAYER_RADIUS = 20
LINE_WIDTH = 2
PLAYER_TURN_SPEED = 300
PLAYER_SPEED = 200
ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE_SECONDS = 0.8
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS
ASTEROID_SPEED_INCREASE = 1.2
SHOT_RADIUS = 5
PLAYER_SHOOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN_SECONDS = 1.5
CELL_SIZE = 32
MAP_WIDTH = CELL_SIZE * 100
MAP_HEIGHT = CELL_SIZE * 50
CAMERA_MARGIN = 50
GRID_SEED = 0
PLAYER_ATTACK_RANGE = 300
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

GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"

BIT_SIZE = 30
BIT_SPEED = 100

# Farben (RGB)
PLAYER_COLOR = (70, 130, 180)          # Füllung, steelblue
PLAYER_BORDER_COLOR = (152, 245, 255)  # vordere Kanten, cadetblue1
PLAYER_BACK_COLOR = (255, 255, 200)       # hintere Kante, dunkelgrau
BIT_COLOR = (110, 80, 110)             # Füllung, plum 50 % dunkler
BIT_BORDER_COLOR = (221, 160, 221)     # Rand, plum

SPAWN_DISTANCE = 1200