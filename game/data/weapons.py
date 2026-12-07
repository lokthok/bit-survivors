# Weapon types. Key: weapon name.
# The weapon handles timing, range and targets. It creates projectiles of projectile_type.
# Look of the projectiles: projectile_style names a style in PROJECTILE_STYLES (data/projectiles.py).
# Color concept (docs/architecture.md, "Farbkonzept"): enemy weapons use "enemy" (warm), player weapons "player" (cool).

WEAPON_DEFINITIONS = {
    "rifle": {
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
        "aim_line": False,
        "aim_line_colors": ((255, 215, 70), (255, 50, 35)),    # aim line turns from the first to the second color while charging (warm: enemy telegraph)
        "aim_line_width": 1,    # width of the aim line in pixels
        "muzzle_animation": "muzzle_blast",    # preset in ANIMATION_DEFINITIONS, None for none
        "muzzle_offset": 35,    # distance of the effect from the owner's center in pixels
        "charge_animation": "bullet_gather",    # forming projectile while charging, preset in ANIMATION_DEFINITIONS, None for none

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,    # 0 = round; > 0 = cartridge bullet pointing in flight direction, body of that many radii behind the round tip (circle only); the tip circle is the hitbox
        "projectile_shapes": {
            "circle": {"radius": 10},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 800,
        "projectile_turn_rate": 60,
        "projectile_homing_time": None,    # seconds of steering after the shot, None = until the end
        "projectile_lifetime": 3,
        "projectile_expire_animation": "bullet_decay",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_dissolve_time": 0.15,    # seconds before the end in which it dissolves, 0 = all at once
        "projectile_hit_animation": "bullet_impact",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_kill_animation": "bullet_pierce",    # instead of the hit animation when the hit kills
        "projectile_trail_animation": "bullet_trail",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_style": "player",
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
        "aim_line": True,
        "aim_line_colors": ((255, 255, 50), (255, 50, 50)),    # aim line turns from the first to the second color while charging (warm: enemy telegraph)
        "aim_line_width": 1,    # width of the aim line in pixels
        "muzzle_animation": "muzzle_blast",    # preset in ANIMATION_DEFINITIONS, None for none
        "muzzle_offset": 38,    # distance of the effect from the owner's center in pixels
        "charge_animation": "bullet_gather",    # forming projectile while charging, preset in ANIMATION_DEFINITIONS, None for none

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,    # 0 = round; > 0 = cartridge bullet pointing in flight direction, body of that many radii behind the round tip (circle only); the tip circle is the hitbox
        "projectile_shapes": {
            "circle": {"radius": 14},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },
        "projectile_speed": 350,
        "projectile_turn_rate": 120,
        "projectile_homing_time": 5.0,    # seconds of steering after the shot, None = until the end
        "projectile_lifetime": 10.0,
        "projectile_expire_animation": "bullet_decay",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_dissolve_time": 0.15,    # seconds before the end in which it dissolves, 0 = all at once
        "projectile_hit_animation": "bullet_impact",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_kill_animation": "bullet_pierce",    # instead of the hit animation when the hit kills
        "projectile_trail_animation": "bullet_trail",    # preset in ANIMATION_DEFINITIONS, None for none
        "projectile_style": "enemy",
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
        "aim_line": False,
        "aim_line_colors": ((255, 215, 70), (255, 50, 35)),    # aim line turns from the first to the second color while charging (warm: enemy telegraph)
        "aim_line_width": 1,    # width of the aim line in pixels
        "muzzle_animation": None,    # preset in ANIMATION_DEFINITIONS, None for none
        "muzzle_offset": 0,    # distance of the effect from the owner's center in pixels
        "charge_animation": None,    # forming projectile while charging, preset in ANIMATION_DEFINITIONS, None for none

        # Projectile
        "projectile_shape": "circle",
        "projectile_tail": 0,    # 0 = round; > 0 = cartridge bullet pointing in flight direction, body of that many radii behind the round tip (circle only); the tip circle is the hitbox
        "projectile_shapes": {
            "circle": {"radius": 50},
            "rectangle": {"width": 100, "height": 100},
            "triangle": {"radius": 60},
            "pentagon": {"radius": 57},
            "hexagon": {"radius": 55},
        },
        "projectile_lifetime": 0.5,
        "projectile_ring_width": 2,    # wave: width of the ring in pixels
        "projectile_style": "enemy",
    },
}
