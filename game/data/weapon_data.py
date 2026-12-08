# Weapon types. Key: weapon name, always <side>_<weapon> with side "player" or "enemy",
# so the name shows who carries it (player_rifle, enemy_rifle, enemy_wave).
# The weapon handles timing, range and targets. It creates projectiles of projectile_type.
# Look of the projectiles: projectile_style names a style in PROJECTILE_STYLES (data/projectile_data.py).
# Color concept (docs/architecture.md, "Farbkonzept"): enemy weapons use an enemy_ style (warm),
# player weapons a player_ style (cool).
#
# Aim line
#   aim_line_colors: the aim line turns from the first to the second color while charging (warm: enemy telegraph).
#   aim_line_width: width of the aim line in pixels.
#
# Muzzle and charge effects (presets in ANIMATION_DEFINITIONS, None for none)
#   muzzle_animation: pressure wave at the muzzle when firing.
#   muzzle_offset: distance of the muzzle from the owner's center in pixels.
#   charge_animation: forming projectile while charging.
#
# Projectile
#   projectile_tail: 0 = round; > 0 = cartridge bullet pointing in flight direction, body of that many radii
#     behind the round tip (circle only); the tip circle is the hitbox.
#   projectile_homing_time: seconds of steering after the shot, None = until the end.
#   projectile_dissolve_time: seconds before the end in which it dissolves, 0 = all at once.
#   projectile_expire_animation, projectile_hit_animation, projectile_trail_animation:
#     presets in ANIMATION_DEFINITIONS, None for none.
#   projectile_kill_animation: instead of the hit animation when the hit kills.
#   projectile_ring_width: wave only, width of the ring in pixels.

WEAPON_DEFINITIONS = {
    # ============================================================
    # Player weapons
    # ============================================================

    "player_rifle": {
        # Weapon
        "projectile_type": "bullet",
        "tags": {"ranged"},
        "reach": {"grounded", "flying"},
        "line_of_sight": True,
        "charge_time": 0.15,
        "stand_while_charging": False,
        "cooldown": 0.1,
        "damage": 1,
        "range": 500,
        "projectile_count": 2,

        # Aim line
        "aim_line": False,
        "aim_line_colors": ((255, 215, 70), (255, 50, 35)),
        "aim_line_width": 1,

        # Muzzle and charge effects
        "muzzle_animation": "muzzle_blast",
        "muzzle_offset": 35,
        "charge_animation": "bullet_gather",

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,
        "projectile_shapes": {
            "circle": {"radius": 10},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 800,
        "projectile_turn_rate": 60,
        "projectile_homing_time": None,
        "projectile_lifetime": 3,
        "projectile_expire_animation": "bullet_decay",
        "projectile_dissolve_time": 0.15,
        "projectile_hit_animation": "bullet_impact",
        "projectile_kill_animation": "bullet_pierce",
        "projectile_trail_animation": "bullet_trail",
        "projectile_style": "player_orb",
    },

    # ============================================================
    # Enemy weapons
    # ============================================================

    "enemy_rifle": {
        # Weapon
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

        # Aim line
        "aim_line": True,
        "aim_line_colors": ((255, 255, 50), (255, 50, 50)),
        "aim_line_width": 1,

        # Muzzle and charge effects
        "muzzle_animation": "muzzle_blast",
        "muzzle_offset": 38,
        "charge_animation": "bullet_gather",

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,
        "projectile_shapes": {
            "circle": {"radius": 14},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 350,
        "projectile_turn_rate": 120,
        "projectile_homing_time": 5.0,
        "projectile_lifetime": 10.0,
        "projectile_expire_animation": "bullet_decay",
        "projectile_dissolve_time": 0.15,
        "projectile_hit_animation": "bullet_impact",
        "projectile_kill_animation": "bullet_pierce",
        "projectile_trail_animation": "bullet_trail",
        "projectile_style": "enemy_orb",
    },
    "enemy_wave": {
        # Weapon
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

        # Aim line
        "aim_line": False,
        "aim_line_colors": ((255, 215, 70), (255, 50, 35)),
        "aim_line_width": 1,

        # Muzzle and charge effects
        "muzzle_animation": None,
        "muzzle_offset": 0,
        "charge_animation": None,

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,
        "projectile_shapes": {
            "circle": {"radius": 50},
            "rectangle": {"width": 100, "height": 100},
            "triangle": {"radius": 60},
            "pentagon": {"radius": 57},
            "hexagon": {"radius": 55},
        },
        "projectile_lifetime": 0.5,
        "projectile_ring_width": 2,
        "projectile_style": "enemy_orb",
    },
}
