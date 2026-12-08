# Player values.
# turn_speed: degrees per second the drawn hexagon turns towards the movement direction.

PLAYER_DEFINITION = {
    # Hitbox is always the incircle of the drawn hexagon. Only a circle: the player rotates,
    # the hexagon corners do not count for hits and collisions.
    "shape": "circle",
    "shapes": {
        "circle": {"radius": 30},
    },
    "speed": 400,
    "turn_speed": 600,
    "max_health": 10,
    "invulnerable_time": 0.5,
    "flying": False,
    "tags": {"player"},
    "target_tags": {"enemy"},
    "immunities": set(),
    "weapons": ["player_rifle"],

    # Body
    "color": (50, 52, 58),
    "border_color": (170, 174, 182),
    "tip_color": (255, 165, 0),
    "line_width": 3,
    "bumper_width": 6,
    "bumper_color": (28, 29, 33),
    "bumper_shorten": 7.5,

    # Health display
    "health_core_radius": 10.5,
    "health_gap": 3,
    "health_color": (144, 238, 162),
    "health_border_color": (79, 131, 89),
    "health_empty_color": (35, 36, 41),
    "health_empty_border_color": (94, 96, 100),
}
