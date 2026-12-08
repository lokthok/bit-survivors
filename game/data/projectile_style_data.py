# Projectile styles: only the look of the projectiles. Key: style name, always <side>_<look> like the weapons
# (player_orb, enemy_orb, enemy_brass). Weapons name a style in "projectile_style"; how fast, how long and
# how strong a projectile is stands in the weapon (data/weapon_data.py).
# Color concept (binding source: docs/architecture.md, section "Farbkonzept"):
#   enemy attacks are warm (dark red inside, gold at the edge: a glowing, hot energy orb),
#   player attacks are cool (turquoise with a green tint, never plain blue; bright core).
# One style per side keeps the look uniform; projectiles differ by shape and behaviour, not by color.
#
# PROJECTILE_STYLE_DEFAULTS lists every setting a style has, with its usual value. A style in PROJECTILE_STYLES
# only names what differs. "(required)": must be set by every style. In PROJECTILE_STYLE_DEFAULTS,
# "(defaults)": the usual values; in a style, "(changed)": where it differs. Code reads a style only through
# get_style() (systems/presets.py), which puts it on top of the defaults.
#
# Look
#   color: main color, used wherever the projectile appears as a whole (trail, decay, impact pieces, wave outline).
#   center_color / edge_color: radial gradient from the center to the edge of the shape.
#   effect_color: light tint of the effects around the shot (gather pieces, pressure wave at the muzzle).
#   core: share of the radius that is plain center_color (0.6 = inner 60 %), the gradient to edge_color lies outside.
#   highlight: opacity of the gloss spot up left (0 none, 1 full), makes the projectile look round.
#   shadow: opacity of the soft dark ring around it (0 none); invisible on dark ground, separates it on bright ground.

from game.systems.definitions import REQUIRED


# ============================================================
# Defaults
# ============================================================

PROJECTILE_STYLE_DEFAULTS = {
    # Look (required)
    "color": REQUIRED,
    "center_color": REQUIRED,
    "edge_color": REQUIRED,
    "effect_color": REQUIRED,

    # Look (defaults)
    "core": 0.4,
    "highlight": 0.8,
    "shadow": 0.35,
}


PROJECTILE_STYLES = {
    # ============================================================
    # Player
    # ============================================================

    "player_orb": {
        # Look (required)
        "color": (70, 210, 215),
        "center_color": (40, 195, 205),
        "edge_color": (185, 245, 250),
        "effect_color": (200, 245, 230),

        # Look (changed)
        "core": 0.35,
    },

    # ============================================================
    # Enemy
    # ============================================================

    "enemy_orb": {
        # Look (required)
        "color": (255, 200, 80),
        "center_color": (235, 95, 45),
        "edge_color": (255, 220, 110),
        "effect_color": (255, 215, 150),
    },
    # Reserved for a later enemy weapon with cartridges: warm like "enemy_orb", metallic instead of glowing
    "enemy_brass": {
        # Look (required)
        "color": (215, 170, 80),
        "center_color": (245, 215, 130),
        "edge_color": (140, 95, 30),
        "effect_color": (255, 225, 160),

        # Look (changed)
        "core": 0.3,
    },
}
