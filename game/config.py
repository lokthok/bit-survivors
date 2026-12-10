# Base values. Only read in __init__, never modified.
# Times in seconds, distances in pixels, speeds in pixels per second.

from pathlib import Path


# ============================================================
# Debug
# ============================================================

DEBUG = False
# DEBUG_SHOW_WEAPON_RANGE: in debug mode, draw the range of the player's weapons as a ring
DEBUG_SHOW_WEAPON_RANGE = False
# LOG_RAW_EVENTS: show every event unformatted in the terminal when it is processed (all types, all data),
# independent of the combat log
LOG_RAW_EVENTS = False
DEBUG_COLOR = (255, 0, 0)
DEBUG_FONT_SIZE = 20
DEBUG_LABEL_MARGIN = 10
# Combat log on screen (debug mode only), a box at the bottom left of the window.
# Size of the box in pixels; as many of the latest lines as fit into the height are shown,
# lines longer than the width are cut off
COMBAT_LOG_WIDTH = 600
COMBAT_LOG_HEIGHT = 250
COMBAT_LOG_FONT_SIZE = 14
COMBAT_LOG_COLOR = (200, 200, 200)
# Distance of the box from the bottom left corner of the window in pixels
COMBAT_LOG_MARGIN = 10
# Box color with opacity (0 to 255, 128 = 50 %), space between box edge and text in pixels
COMBAT_LOG_BACKGROUND = (0, 0, 0, 200)
COMBAT_LOG_PADDING = 6


# ============================================================
# Logic
# ============================================================

# LOGIC_RATE: logic steps per second, independent of the frame rate. Every step advances the game by 1 / LOGIC_RATE seconds.
# MAX_LOGIC_STEPS: at most this many logic steps per frame. If the computer cannot keep up, the game slows down
# for a moment instead of falling further and further behind.
LOGIC_RATE = 120
MAX_LOGIC_STEPS = 8
# LOGIC_SEED: start value for the chance that changes the game (systems/randomness.py). None = a new one every run;
# a fixed number gives the same game every time, e.g. for tests.
LOGIC_SEED = None


# ============================================================
# Start
# ============================================================

START_MAP = "test_range"


# ============================================================
# Screen
# ============================================================

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
LINE_WIDTH = 2


# ============================================================
# Graphics
# ============================================================

# Player: drawn larger by this factor, then shrunk with smoothing.
PLAYER_SUPERSAMPLING = 4

# Enemies
# ENEMY_RENDER_MODE: "pixel" draws smaller and enlarges without smoothing, "smooth" works like the player.
# ENEMY_PIXEL_SIZE: pixel mode, size of one visible pixel, the same for every enemy.
# ENEMY_SUPERSAMPLING: smooth mode, factor like PLAYER_SUPERSAMPLING.
# ENEMY_LINE_WIDTH: border width, lies inside the shape.
ENEMY_RENDER_MODE = "smooth"
ENEMY_PIXEL_SIZE = 3
ENEMY_SUPERSAMPLING = 4
ENEMY_LINE_WIDTH = 4

# Projectiles
# PROJECTILE_SUPERSAMPLING: rendered once per style and shape, larger by this factor, then shrunk with smoothing.
# PROJECTILE_SHADOW_WIDTH: how far the soft shadow reaches beyond the shape, in pixels.
# PROJECTILE_ANGLE_STEP: projectiles with a tail are turned in steps of this many degrees, each angle cached once.
PROJECTILE_SUPERSAMPLING = 4
PROJECTILE_SHADOW_WIDTH = 1.5
PROJECTILE_ANGLE_STEP = 5

# Hit flash: a hit enemy changes its colors for a moment.
# HIT_FLASH_MODE: "fixed" uses border and core in the colors below, the same for every enemy;
# "invert" turns every color c into 255 - c; "swap" swaps border and core.
HIT_FLASH_MODE = "swap"
HIT_FLASH_DURATION = 0.09
HIT_FLASH_BORDER_COLOR = (255, 255, 255)
HIT_FLASH_CORE_COLOR = (140, 140, 140)


# ============================================================
# Grid and camera
# ============================================================

CELL_SIZE = 32
CAMERA_MARGIN = 50


# ============================================================
# Assets
# ============================================================

GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"
