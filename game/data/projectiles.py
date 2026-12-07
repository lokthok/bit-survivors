# Projectile styles. Key: style name. Weapons name a style in "projectile_style".
# Color concept (binding source: docs/architecture.md, section "Farbkonzept"):
#   enemy attacks are warm (dark red inside, gold at the edge: a glowing, hot energy orb),
#   player attacks are cool (turquoise with a green tint, never plain blue; bright core).
# One style per side keeps the look uniform; projectiles differ by shape and behaviour, not by color.
#
# color: main color, used wherever the projectile appears as a whole (trail, decay, impact pieces, wave outline),
# center_color / edge_color: radial gradient from the center to the edge of the shape,
# highlight: opacity of the gloss spot up left (0 none, 1 full), makes the projectile look round,
# shadow: opacity of the soft dark ring around it (0 none); invisible on dark ground, separates it on bright ground,
# effect_color: light tint of the effects around the shot (gather pieces, pressure wave at the muzzle).

PROJECTILE_STYLES = {
    "enemy": {
        "color": (255, 165, 50),
        "center_color": (150, 15, 25),
        "edge_color": (255, 210, 80),
        "highlight": 0.55,
        "shadow": 0.45,
        "effect_color": (255, 215, 150),
    },
    "player": {
        "color": (60, 225, 185),
        "center_color": (230, 255, 245),
        "edge_color": (35, 200, 160),
        "highlight": 0.35,
        "shadow": 0.45,
        "effect_color": (200, 245, 230),
    },
}
