from pathlib import Path

# Base values. Only read in __init__, never modified.
# Times in seconds, distances in pixels, speeds in pixels per second.


# Debug
DEBUG = True
DEBUG_COLOR = (255, 0, 0)
DEBUG_FONT_SIZE = 20
DEBUG_LABEL_MARGIN = 10


# Screen
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
LINE_WIDTH = 2


# Map and camera
CELL_SIZE = 32
MAP_WIDTH = CELL_SIZE * 100
MAP_HEIGHT = CELL_SIZE * 50
CAMERA_MARGIN = 50
MAP_BORDER_COLOR = (30, 150, 255)


# Background grid
GRID_SEED = 0
GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"

# Variant "Space"
# GRID_CHARS = [" ", ".", ",", "'", "`", "+"]
# GRID_WEIGHTS = [40, 8, 4, 3, 2, 1]
# GRID_COLOR = (40, 40, 50)
# GRID_FONT_SIZE = 18

# Variant "Technical"
# GRID_CHARS = [" ", "+", "-", "|", ":", "0", "1"]
# GRID_WEIGHTS = [60, 6, 3, 3, 2, 1, 1]
# GRID_COLOR = (30, 45, 60)
# GRID_FONT_SIZE = 16

# Variant "Memory dump"
GRID_CHARS = [" ", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "x"]
GRID_WEIGHTS = [70, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1]
GRID_COLOR = (25, 50, 35)
GRID_FONT_SIZE = 14


# Player
PLAYER_RADIUS = 30
PLAYER_SPEED = 200
PLAYER_COLOR = (50, 52, 58)
PLAYER_BORDER_COLOR = (170, 174, 182)
PLAYER_TIP_COLOR = (255, 165, 0)
PLAYER_SUPERSAMPLING = 4
PLAYER_LINE_WIDTH = 3
PLAYER_BUMPER_WIDTH = 6
PLAYER_BUMPER_COLOR = (28, 29, 33)
PLAYER_BUMPER_SHORTEN = 7.5
PLAYER_HEALTH = 10
PLAYER_INVULNERABLE_TIME = 0.5
PLAYER_HEALTH_CORE_RADIUS = 10.5
PLAYER_HEALTH_GAP = 3
PLAYER_HEALTH_COLOR = (144, 238, 162)
PLAYER_HEALTH_BORDER_COLOR = (79, 131, 89)
PLAYER_HEALTH_EMPTY_COLOR = (35, 36, 41)
PLAYER_HEALTH_EMPTY_BORDER_COLOR = (94, 96, 100)


# Rifle (default weapon)
RIFLE_COOLDOWN = 1.5
RIFLE_DAMAGE = 1
RIFLE_RANGE = 300
RIFLE_PROJECTILE_COUNT = 2


# Bullet (rifle projectile)
BULLET_RADIUS = 5
BULLET_SPEED = 500
BULLET_COLOR = "papayawhip"


# Bit
BIT_SIZE = 30
BIT_SPEED = 100
BIT_COLOR = (110, 80, 110)             # fill, plum 50 % darker
BIT_BORDER_COLOR = (221, 160, 221)     # border, plum
BIT_HEALTH = 2
BIT_WAVE_RADIUS = 50
BIT_WAVE_COLOR = (50, 150, 200)
BIT_ATTACK_BUFFER = 25
BIT_CHARGE_TIME = 0.5
BIT_WAVE_TIME = 0.3
BIT_ATTACK_COOLDOWN = 3
BIT_WAVE_DAMAGE = 1


# Spawner
SPAWN_DISTANCE = 1200
SPAWN_INTERVAL = 1.0
