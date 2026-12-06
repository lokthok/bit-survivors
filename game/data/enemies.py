# Enemy types. Key: type name. Enemy builds itself from its entry.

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
        "weapons": ["wave"],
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
        "weapons": ["rifle_enemy"],
        "on_death": [
            {"effect": "crumble", "animation": "crumble_medium"},
            {"effect": "spawn", "enemy": "bit", "count": (1, 3), "spread": 20},
        ],
    },
}
