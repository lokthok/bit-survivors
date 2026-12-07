from pathlib import Path

# Base values. Only read in __init__, never modified.
# Times in seconds, distances in pixels, speeds in pixels per second.


# ============================================================
# Config
# ============================================================

# Debug
DEBUG = False
DEBUG_COLOR = (255, 0, 0)
DEBUG_FONT_SIZE = 20
DEBUG_LABEL_MARGIN = 10


# Screen
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
LINE_WIDTH = 2


# Graphics
PLAYER_SUPERSAMPLING = 4
ENEMY_RENDER_MODE = "smooth"    # "pixel": draw smaller, enlarge without smoothing. "smooth": like the player
ENEMY_PIXEL_SIZE = 3           # pixel mode: size of one visible pixel, the same for every enemy
ENEMY_SUPERSAMPLING = 4        # smooth mode
ENEMY_LINE_WIDTH = 4           # border width, lies inside the shape
PROJECTILE_SUPERSAMPLING = 4   # projectiles are rendered once per style and shape, larger, then shrunk with smoothing
PROJECTILE_SHADOW_WIDTH = 1.5  # how far the soft shadow reaches beyond the shape, in pixels
PROJECTILE_ANGLE_STEP = 5      # projectiles with a tail are turned in steps of this many degrees, each angle cached once

# Hit flash: a hit enemy changes its colors for a moment.
# "fixed": border and core in the colors below, the same for every enemy. "invert": every color c becomes 255 - c.
# "swap": border and core swap their colors.
HIT_FLASH_MODE = "swap"
HIT_FLASH_DURATION = 0.09
HIT_FLASH_BORDER_COLOR = (255, 255, 255)
HIT_FLASH_CORE_COLOR = (140, 140, 140)


# Grid and camera
CELL_SIZE = 32
CAMERA_MARGIN = 50


# Assets
GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"
