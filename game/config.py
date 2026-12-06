from pathlib import Path

# Base values. Only read in __init__, never modified.
# Times in seconds, distances in pixels, speeds in pixels per second.


# ============================================================
# Config
# ============================================================

# Debug
DEBUG = True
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

# Hit flash: enemies are briefly covered in these colors when hit. Phases in order: (color, seconds).
HIT_FLASH = [((255, 0, 0), 0.03), ((255, 255, 255), 0.06)]
HIT_FLASH_ALPHA = 204          # 0-255, 204 is 80 % opacity


# Grid and camera
CELL_SIZE = 32
CAMERA_MARGIN = 50


# Assets
GRID_FONT = Path(__file__).resolve().parent.parent / "assets" / "fonts" / "JetBrainsMono-Regular.ttf"
