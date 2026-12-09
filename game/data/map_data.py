# Map types. Key: map name.
#
# MAP_DEFAULTS lists every setting a map has, with its usual value. An entry in MAP_DEFINITIONS
# only names what differs, in the same order and under the same headings. A name that is not in
# MAP_DEFAULTS (e.g. a typo) stops the game at once.
# Every group is split in two. "(required)": must be set by every map, there is no usual value.
# In MAP_DEFAULTS, "(defaults)": the usual values. In a map, "(changed)": where this map differs
# from the usual value; everything it does not name keeps its default.
#
# Gameplay
#   width, height: size of the playing field in pixels, best a multiple of CELL_SIZE.
#   spawn_enemies: enemy types the spawner picks from at random (ENEMY_DEFINITIONS, data/enemy_data.py).
#   spawn_distance: distance from the player at which enemies appear, spawn_interval: seconds between two.
#   place_enemies: enemies placed at fixed spots, a list of dicts, e.g.
#     {"enemy": "byte", "cell": (10, 5), "changed": {"ai_type": "idle", "weapons": []}}
#     enemy: name in ENEMY_DEFINITIONS. cell: column and row in the map, the enemy stands in the middle of it.
#     changed: values of the enemy that differ only at this spot, put on top of its entry.
#
# Look
#   border_color: the line around the playing field.
#   grid_*: background grid of characters. grid_chars and grid_weights belong together: one weight per
#     character, a higher weight appears more often. The usual values are the variant "Memory dump",
#     further variants are at the end of this file.

from game.config import CELL_SIZE
from game.systems.definitions import REQUIRED


# ============================================================
# Defaults
# ============================================================

MAP_DEFAULTS = {
    # Gameplay (required)
    "width": REQUIRED,
    "height": REQUIRED,
    "spawn_enemies": REQUIRED,

    # Gameplay (defaults)
    "spawn_distance": 1200,
    "spawn_interval": 1.0,
    "place_enemies": [],

    # Look (defaults)
    "border_color": (30, 150, 255),
    "grid_seed": 0,
    "grid_chars": [" ", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "x"],
    "grid_weights": [70, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    "grid_color": (25, 50, 35),
    "grid_font_size": 14,
}


# ============================================================
# Maps
# ============================================================

MAP_DEFINITIONS = {
    "main": {
        # Gameplay (required)
        "width": CELL_SIZE * 100,
        "height": CELL_SIZE * 50,
        "spawn_enemies": ["bit", "byte"],
    },
    "test_range": {
        # Gameplay (required)
        "width": CELL_SIZE * 50,
        "height": CELL_SIZE * (20 + 20),
        "spawn_enemies": [],

        # Gameplay (changed)
        "place_enemies": [
            {
                "enemy": "byte",
                "cell": (10, 10),
                "changed": {"ai_type": "idle", "weapons": [], "immortal": True},
            }, {
                "enemy": "byte",
                "cell": (10, 30),
                "changed": {"ai_type": "idle", "weapons": ["enemy_rifle"], "immortal": True},
        }],
    }
}


# ============================================================
# Background grid variants
# ============================================================

# To be copied into a map entry under "Look (changed)".

# Variant "Space"
# "grid_chars": [" ", ".", ",", "'", "`", "+"],
# "grid_weights": [40, 8, 4, 3, 2, 1],
# "grid_color": (40, 40, 50),
# "grid_font_size": 18,

# Variant "Technical"
# "grid_chars": [" ", "+", "-", "|", ":", "0", "1"],
# "grid_weights": [60, 6, 3, 3, 2, 1, 1],
# "grid_color": (30, 45, 60),
# "grid_font_size": 16,
