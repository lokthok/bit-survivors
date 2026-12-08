# Enemy types. Key: type name. Enemy builds itself from its entry.
# Colors follow the color concept in docs/architecture.md ("Farbkonzept"): the border is clearly brighter than the core;
# enemy attacks use the warm projectile style "enemy_orb" (data/projectile_data.py).

ENEMY_DEFINITIONS = {
    "bit": {
        "shape": "rectangle",
        "shapes": {
            "circle": {"radius": 15},
            "rectangle": {"width": 30, "height": 30},
            "triangle": {"radius": 20},
            "pentagon": {"radius": 18},
            "hexagon": {"radius": 17},
        },
        "max_health": 2,
        "speed": 100,
        "color": (25, 85, 65),
        "border_color": (90, 220, 160),
        "flying": False,
        "tags": {"enemy"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "chaser",
        "weapons": ["enemy_wave"],
        "on_death": [
            {"effect": "crumble", "animation": "crumble_small"},
        ],
    },
    "byte": {
        "shape": "pentagon",
        "shapes": {
            "circle": {"radius": 15},
            "rectangle": {"width": 30, "height": 30},
            "triangle": {"radius": 20},
            "pentagon": {"radius": 35},
            "hexagon": {"radius": 17},
        },
        "max_health": 3,
        "speed": 80,
        "color": (70, 35, 110),
        "border_color": (190, 135, 255),
        "flying": False,
        "tags": {"enemy"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "ranger",
        "weapons": ["enemy_rifle"],
        "on_death": [
            {"effect": "crumble", "animation": "crumble_medium"},
            {"effect": "spawn", "enemy": "bit", "count": (1, 3), "spread": 20},
        ],
    },
}
