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
        "color": (110, 80, 110),
        "border_color": (221, 160, 221),
        "flying": False,
        "tags": {"enemy"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "chaser",
        "weapons": ["wave"],
    },
    "byte": {
        "shape": "pentagon",
        "shapes": {
            "circle": {"radius": 15},
            "rectangle": {"width": 30, "height": 30},
            "triangle": {"radius": 20},
            "pentagon": {"radius": 25},
            "hexagon": {"radius": 17},
        },
        "max_health": 3,
        "speed": 80,
        "color": (150, 80, 110),
        "border_color": (255, 160, 230),
        "flying": False,
        "tags": {"enemy"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "ranger",
        "weapons": ["rifle_enemy"],
    },
}
