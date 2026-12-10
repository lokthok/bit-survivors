# Enemy types. Key: type name. Enemy builds itself from its entry.
# Colors follow the color concept in docs/architecture.md ("Farbkonzept"): the border is clearly brighter than the core;
# enemy attacks use the warm projectile style "enemy_orb" (data/projectile_style_data.py).
#
# ENEMY_DEFAULTS lists every setting an enemy has, with its usual value. An entry in ENEMY_DEFINITIONS
# only names what differs, in the same order and under the same headings. A name that is not in
# ENEMY_DEFAULTS (e.g. a typo) stops the game at once.
# Every group is split in two. "(required)": must be set by every enemy, there is no usual value.
# In ENEMY_DEFAULTS, "(defaults)": the usual values. In an enemy, "(changed)": where this enemy differs
# from the usual value; everything it does not name keeps its default.
#
# Order: what is tuned for gameplay first, what is set once and then left alone last.
#
# Gameplay
#   ai_type: movement, a class in AI_TYPES (systems/ai.py), e.g. "chaser", "ranger".
#   weapons: names in WEAPON_DEFINITIONS (data/weapon_data.py).
#   immortal: unit can not be killed, its health refills at 0.
#   invulnerable_time: seconds without damage after a hit.
#   on_death: effects when it dies, each a dict with the name in "effect" (EFFECTS in systems/effects.py),
#     e.g. crumble into pieces or spawn other enemies.
#   remove_on_death: True: leaves the game after its death effects.
#
# Identity
#   flying: layer, flying or grounded. tags: what it is. target_tags: what it attacks.
#   immunities: attack types (weapon tags) that cannot hit it.
#
# Look
#   shape: the active shape, shapes: one set of values per shape, so the shape can be switched quickly.
#   color: core, border_color: border.

from game.systems.definitions import REQUIRED


# ============================================================
# Defaults
# ============================================================

ENEMY_DEFAULTS = {
    # Gameplay (required)
    "max_health": REQUIRED,
    "speed": REQUIRED,
    "ai_type": REQUIRED,
    "weapons": REQUIRED,

    # Gameplay (defaults)
    "immortal": False,
    "invulnerable_time": 0,
    "on_death": [],
    "remove_on_death": True,

    # Identity (defaults)
    "flying": False,
    "tags": {"enemy"},
    "target_tags": {"player"},
    "immunities": set(),

    # Look (required)
    "shape": REQUIRED,
    "shapes": REQUIRED,
    "color": REQUIRED,
    "border_color": REQUIRED,
}


# ============================================================
# Enemies
# ============================================================

ENEMY_DEFINITIONS = {
    "bit": {
        # Gameplay (required)
        "max_health": 2,
        "speed": 100,
        "ai_type": "chaser",
        "weapons": ["enemy_wave"],

        # Gameplay (changed)
        "on_death": [
            {"effect": "crumble", "animation": "crumble_small"},
        ],

        # Look (required)
        "shape": "rectangle",
        "shapes": {
            "circle": {"radius": 15},
            "rectangle": {"width": 30, "height": 30},
            "triangle": {"radius": 20},
            "pentagon": {"radius": 18},
            "hexagon": {"radius": 17},
        },
        "color": (25, 85, 65),
        "border_color": (90, 220, 160),
    },
    "byte": {
        # Gameplay (required)
        "max_health": 3,
        "speed": 80,
        "ai_type": "ranger",
        "weapons": ["enemy_rifle"],

        # Gameplay (changed)
        "on_death": [
            {"effect": "crumble", "animation": "crumble_medium"},
            {"effect": "spawn", "enemy": "bit", "count": (1, 3), "spread": 20},
        ],

        # Look (required)
        "shape": "pentagon",
        "shapes": {
            "circle": {"radius": 15},
            "rectangle": {"width": 30, "height": 30},
            "triangle": {"radius": 20},
            "pentagon": {"radius": 35},
            "hexagon": {"radius": 17},
        },
        "color": (70, 35, 110),
        "border_color": (190, 135, 255),
    },
}
