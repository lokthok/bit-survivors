# Enemy types. Key: type name. Enemy builds itself from its entry.

ENEMY_DEFINITIONS = {
    "bit": {
        "shape": "rectangle",
        "size": 30,
        "max_health": 2,
        "speed": 100,
        "color": (110, 80, 110),
        "border_color": (221, 160, 221),
        "tags": {"enemy", "grounded", "melee"},
        "target_tags": {"player"},
        "immunities": set(),
        "ai_type": "chaser",
    },
}
