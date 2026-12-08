# The player.
#
# PLAYER_DEFAULTS lists every setting the player has, with its usual value. PLAYER_DEFINITION only names
# what differs, in the same order and under the same headings. A name that is not in PLAYER_DEFAULTS
# (e.g. a typo) stops the game at once.
# Every group is split in two. "(required)": must be set, there is no usual value.
# In PLAYER_DEFAULTS, "(defaults)": the usual values. In PLAYER_DEFINITION, "(changed)": where it differs
# from the usual value; everything it does not name keeps its default.
#
# Gameplay
#   weapons: names in WEAPON_DEFINITIONS (data/weapon_data.py).
#   turn_speed: degrees per second the drawn hexagon turns towards the movement direction.
#   invulnerable_time: seconds without damage after a hit.
#
# Identity
#   flying: layer, flying or grounded. tags: what it is. target_tags: what it attacks.
#   immunities: attack types (weapon tags) that cannot hit it.
#
# Look
#   shape, shapes: the hitbox is always the incircle of the drawn hexagon. Only a circle: the player rotates,
#     the hexagon corners do not count for hits and collisions.
#   Body: hexagon in color with a border, bumper and orange tip at the front show the direction.
#   Health display: 4 segments around a round core in the middle of the body.

from game.systems.definitions import REQUIRED


# ============================================================
# Defaults
# ============================================================

PLAYER_DEFAULTS = {
    # Gameplay (required)
    "max_health": REQUIRED,
    "speed": REQUIRED,
    "weapons": REQUIRED,

    # Gameplay (defaults)
    "turn_speed": 600,
    "invulnerable_time": 0.5,

    # Identity (defaults)
    "flying": False,
    "tags": {"player"},
    "target_tags": {"enemy"},
    "immunities": set(),

    # Look (required)
    "shapes": REQUIRED,

    # Look (defaults), hitbox
    "shape": "circle",

    # Look (defaults), body
    "color": (50, 52, 58),
    "border_color": (170, 174, 182),
    "tip_color": (255, 165, 0),
    "line_width": 3,
    "bumper_width": 6,
    "bumper_color": (28, 29, 33),
    "bumper_shorten": 7.5,

    # Look (defaults), health display
    "health_core_radius": 10.5,
    "health_gap": 3,
    "health_color": (144, 238, 162),
    "health_border_color": (79, 131, 89),
    "health_empty_color": (35, 36, 41),
    "health_empty_border_color": (94, 96, 100),
}


# ============================================================
# Player
# ============================================================

PLAYER_DEFINITION = {
    # Gameplay (required)
    "max_health": 10,
    "speed": 400,
    "weapons": ["player_rifle"],

    # Look (required)
    "shapes": {
        "circle": {"radius": 30},
    },
}
