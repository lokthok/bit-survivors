# Weapon types. Key: weapon name, always <side>_<weapon> with side "player" or "enemy",
# so the name shows who carries it (player_rifle, enemy_rifle, enemy_wave).
# The weapon handles timing, range and targets. It creates projectiles of projectile_type.
#
# WEAPON_DEFAULTS lists every setting a weapon has, with its usual value. An entry in WEAPON_DEFINITIONS
# only names what differs, in the same order and under the same headings. REQUIRED: no usual value,
# every entry must name it. A name that is not in WEAPON_DEFAULTS (e.g. a typo) stops the game at once.
# Every group is split in two. "(required)": must be set by every weapon, there is no usual value.
# In WEAPON_DEFAULTS, "(defaults)": the usual values. In a weapon, "(changed)": where this weapon differs
# from the usual value; everything it does not name keeps its default.
#
# Order: what is tuned for gameplay first, what is set once and then left alone last.
#
# Gameplay
#   charge_time: seconds from choosing targets to firing, stand_while_charging: owner stands still meanwhile.
#   projectile_count: targets per shot, one projectile each.
#   projectile_speed, projectile_turn_rate: bullet only, px/s and degrees per second towards the target.
#   projectile_homing_time: seconds of steering after the shot, None = until the end.
#
# Identity
#   reach: layers it can hit, line_of_sight: not checked yet, walls do not exist.
#
# Look
#   projectile_style: a style in PROJECTILE_STYLES (data/projectile_style_data.py). Color concept
#     (docs/architecture.md, "Farbkonzept"): enemy weapons use an enemy_ style (warm), player weapons a player_ style (cool).
#   projectile_tail: 0 = round; > 0 = cartridge bullet pointing in flight direction, body of that many radii
#     behind the round tip (circle only); the tip circle is the hitbox.
#   projectile_ring_width: wave only, width of the ring in pixels.
#   aim_line: draw a line to each target while charging.
#   aim_line_colors: the aim line turns from the first to the second color while charging (warm: enemy telegraph).
#   aim_line_width: width of the aim line in pixels.
#
# Effects (presets in ANIMATION_DEFINITIONS, None for none)
#   muzzle_animation: pressure wave at the muzzle when firing.
#   muzzle_offset: distance of the muzzle from the owner's center in pixels.
#   charge_animation: forming projectile while charging.
#   projectile_dissolve_time: seconds before the end in which it dissolves, 0 = all at once.
#   projectile_expire_animation, projectile_hit_animation, projectile_trail_animation: as named.
#   projectile_kill_animation: instead of the hit animation when the hit kills.

from game.systems.definitions import REQUIRED


# ============================================================
# Defaults
# ============================================================

WEAPON_DEFAULTS = {
    # Gameplay (required)
    "range": REQUIRED,
    "damage": REQUIRED,
    "cooldown": REQUIRED,
    "projectile_lifetime": REQUIRED,

    # Gameplay (defaults)
    "charge_time": 0,
    "stand_while_charging": False,
    "projectile_count": 1,
    "projectile_speed": 600,
    "projectile_turn_rate": 0,
    "projectile_homing_time": None,

    # Identity (required)
    "projectile_type": REQUIRED,
    "tags": REQUIRED,

    # Identity (defaults)
    "reach": {"grounded", "flying"},
    "line_of_sight": True,

    # Look (required)
    "projectile_style": REQUIRED,
    "projectile_shape": REQUIRED,
    "projectile_shapes": REQUIRED,

    # Look (defaults)
    "projectile_tail": 0,
    "projectile_ring_width": 2,
    "aim_line": False,
    "aim_line_colors": ((255, 215, 70), (255, 50, 35)),
    "aim_line_width": 1,

    # Effects (defaults)
    "muzzle_animation": None,
    "muzzle_offset": 0,
    "charge_animation": None,
    "projectile_dissolve_time": 0,
    "projectile_expire_animation": None,
    "projectile_hit_animation": None,
    "projectile_kill_animation": None,
    "projectile_trail_animation": None,
}


WEAPON_DEFINITIONS = {
    # ============================================================
    # Player weapons
    # ============================================================

    "player_rifle": {
        # Gameplay (required)
        "range": 500,
        "damage": 1,
        "cooldown": 0.1,
        "projectile_lifetime": 3,

        # Gameplay (changed)
        "charge_time": 0.15,
        "projectile_count": 2,
        "projectile_speed": 800,
        "projectile_turn_rate": 60,

        # Identity (required)
        "projectile_type": "bullet",
        "tags": {"ranged"},

        # Look (required)
        "projectile_style": "player_orb",
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 10},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },

        # Effects (changed)
        "muzzle_animation": "muzzle_blast",
        "muzzle_offset": 35,
        "charge_animation": "bullet_gather",
        "projectile_dissolve_time": 0.15,
        "projectile_expire_animation": "bullet_decay",
        "projectile_hit_animation": "bullet_impact",
        "projectile_kill_animation": "bullet_pierce",
        "projectile_trail_animation": "bullet_trail",
    },

    # ============================================================
    # Enemy weapons
    # ============================================================

    "enemy_rifle": {
        # Gameplay (required)
        "range": 500,
        "damage": 1,
        "cooldown": 3,
        "projectile_lifetime": 10.0,

        # Gameplay (changed)
        "charge_time": 1,
        "stand_while_charging": True,
        "projectile_speed": 350,
        "projectile_turn_rate": 120,
        "projectile_homing_time": 5.0,

        # Identity (required)
        "projectile_type": "bullet",
        "tags": {"ranged"},

        # Look (required)
        "projectile_style": "enemy_orb",
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 14},
            "rectangle": {"width": 10, "height": 10},
            "triangle": {"radius": 6},
            "pentagon": {"radius": 6},
            "hexagon": {"radius": 6},
        },

        # Look (changed)
        "aim_line": True,
        "aim_line_colors": ((255, 255, 50), (255, 50, 50)),

        # Effects (changed)
        "muzzle_animation": "muzzle_blast",
        "muzzle_offset": 38,
        "charge_animation": "bullet_gather",
        "projectile_dissolve_time": 0.15,
        "projectile_expire_animation": "bullet_decay",
        "projectile_hit_animation": "bullet_impact",
        "projectile_kill_animation": "bullet_pierce",
        "projectile_trail_animation": "bullet_trail",
    },
    "enemy_wave": {
        # Gameplay (required)
        "range": 75,
        "damage": 1,
        "cooldown": 3,
        "projectile_lifetime": 0.5,

        # Gameplay (changed)
        "charge_time": 0.3,
        "stand_while_charging": True,

        # Identity (required)
        "projectile_type": "wave",
        "tags": {"melee"},

        # Look (required)
        "projectile_style": "enemy_orb",
        "projectile_shape": "circle",
        "projectile_shapes": {
            "circle": {"radius": 50},
            "rectangle": {"width": 100, "height": 100},
            "triangle": {"radius": 60},
            "pentagon": {"radius": 57},
            "hexagon": {"radius": 55},
        },
    },
}
