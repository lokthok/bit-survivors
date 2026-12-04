# Weapon types. Key: weapon name.

WEAPON_DEFINITIONS = {
    "rifle": {
        "cooldown": 1.5,
        "damage": 1,
        "range": 300,
        "projectile_count": 2,

        # Projectile
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 5},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 500,
        "projectile_color": "papayawhip",
    },
    "wave": {
        "shape": "circle",
        "shapes": {
            "circle": {"radius": 50},
            "rectangle": {"width": 100, "height": 100},
            "triangle": {"radius": 60},
            "pentagon": {"radius": 57},
            "hexagon": {"radius": 55},
        },
        "color": (50, 150, 200),
        "charge_time": 0.5,
        "wave_time": 0.3,
        "cooldown": 3,
        "damage": 1,
    },
}
