# Weapon types. Key: weapon name.
# The weapon handles timing, range and targets. It creates projectiles of projectile_type.

WEAPON_DEFINITIONS = {
    "rifle": {
        "projectile_type": "bullet",
        "tags": {"ranged"},
        "reach": {"grounded", "flying"},
        "line_of_sight": True,
        "charge_time": 0,
        "stand_while_charging": False,
        "cooldown": 1.5,
        "damage": 1,
        "range": 500,
        "projectile_count": 5,

        # Projectile
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 5},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 200,
        "projectile_turn_rate": 0,
        "projectile_lifetime": 3,
        "projectile_color": "papayawhip",
    },
    "rifle_enemy": {
        "projectile_type": "bullet",
        "tags": {"ranged"},
        "reach": {"grounded", "flying"},
        "line_of_sight": True,
        "charge_time": 1,
        "stand_while_charging": True,
        "cooldown": 3,
        "damage": 1,
        "range": 500,
        "projectile_count": 1,

        # Projectile
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 5},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 400,
        "projectile_turn_rate": 30,
        "projectile_lifetime": 3,
        "projectile_color": "papayawhip",
    },
    "wave": {
        "projectile_type": "wave",
        "tags": {"melee"},
        "reach": {"grounded", "flying"},
        "line_of_sight": True,
        "charge_time": 0.3,
        "stand_while_charging": True,
        "cooldown": 3,
        "damage": 1,
        "range": 75,
        "projectile_count": 1,

        # Projectile
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 50},
            "rectangle": {"width": 100, "height": 100},
            "triangle": {"radius": 60},
            "pentagon": {"radius": 57},
            "hexagon": {"radius": 55},
        },
        "projectile_lifetime": 0.5,
        "projectile_color": (50, 150, 200),
    },
}
