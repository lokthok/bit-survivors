# Map types. Key: map name.

from game.config import CELL_SIZE

MAP_DEFINITIONS = {
    "default": {
        "width": CELL_SIZE * 100,
        "height": CELL_SIZE * 50,
        "border_color": (30, 150, 255),

        # Background grid, variant "Memory dump"
        "grid_seed": 0,
        "grid_chars": [" ", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "x"],
        "grid_weights": [70, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
        "grid_color": (25, 50, 35),
        "grid_font_size": 14,

        # Spawner
        "spawn_enemies": ["bit", "byte"],
        "spawn_distance": 1200,
        "spawn_interval": 1.0,
    },
}

# Further background grid variants, to be copied into a map entry in place of the grid values above.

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
