# Projectile styles. Key: style name, always <side>_<look> like the weapons (player_orb, enemy_orb, enemy_brass).
# Weapons name a style in "projectile_style".
# Color concept (binding source: docs/architecture.md, section "Farbkonzept"):
#   enemy attacks are warm (dark red inside, gold at the edge: a glowing, hot energy orb),
#   player attacks are cool (turquoise with a green tint, never plain blue; bright core).
# One style per side keeps the look uniform; projectiles differ by shape and behaviour, not by color.
#
# color: main color, used wherever the projectile appears as a whole (trail, decay, impact pieces, wave outline),
# center_color / edge_color: radial gradient from the center to the edge of the shape,
# core: share of the radius that is plain center_color (0.6 = inner 60 %), the gradient to edge_color lies outside,
# highlight: opacity of the gloss spot up left (0 none, 1 full), makes the projectile look round,
# shadow: opacity of the soft dark ring around it (0 none); invisible on dark ground, separates it on bright ground,
# effect_color: light tint of the effects around the shot (gather pieces, pressure wave at the muzzle).

PROJECTILE_STYLES = {
    # ============================================================
    # Player
    # ============================================================

    "player_orb": {
        "color": (70, 210, 215),
        "center_color": (40, 195, 205),
        "edge_color": (185, 245, 250),
        "core": 0.35,
        "highlight": 0.8,
        "shadow": 0.35,
        "effect_color": (200, 245, 230),
    },

    # ============================================================
    # Enemy
    # ============================================================

    "enemy_orb": {
        "color": (255, 200, 80),
        "center_color": (235, 95, 45),
        "edge_color": (255, 220, 110),
        "core": 0.4,
        "highlight": 0.8,
        "shadow": 0.35,
        "effect_color": (255, 215, 150),
    },
    # Reserved for a later enemy weapon with cartridges: warm like "enemy_orb", metallic instead of glowing
    "enemy_brass": {
        "color": (215, 170, 80),
        "center_color": (245, 215, 130),
        "edge_color": (140, 95, 30),
        "core": 0.3,
        "highlight": 0.8,
        "shadow": 0.35,
        "effect_color": (255, 225, 160),
    },
}
