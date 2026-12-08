# Animation presets. Key: preset name. Effects name a preset and build themselves from its entry.
# Every preset names its type ("particles", "blast", "gather", "trail"): which effect can draw it,
# see systems/presets.py. The values below the type belong to that effect.
#
# Particles (Animation: crumbling, decay, impact)
#   count: number of pieces, size: edge length in pixels (min, max), speed: start speed in px/s (min, max).
#   cluster_size: pieces per cluster (min, max), cluster_spread: max angle between pieces of a cluster in degrees.
#   drag: braking per second (higher stops sooner), rise: upward acceleration in px/s², lifetime: seconds until gone.
#   inherit: share of the source's own velocity the pieces keep (0 = burst in place, 1 = keep flying along).
#   burst_angle: (min, max) direction of the clusters in degrees relative to the source's movement, randomly to
#     the left or right; (0, 360) all around, (60, 120) sideways, (150, 180) backwards.
#   appear_delay: seconds the pieces already move but are invisible, then they pop up at full opacity.
#   hold: seconds they stand still after popping up (freeze frame), then they move on and fade out.
#   core_count: extra pieces in a tight bundle in direction core_angle (relative to the movement, 180 = straight back)
#     with at most core_spread degrees deviation; count is the number of the other pieces.
#
# Blast (soft cone from the muzzle in shot direction, added onto the screen)
#   length: ahead of the muzzle, inset: base behind the muzzle (inside the owner), width: at the base, in pixels.
#   curve: how much the long sides bend inwards (1 = straight triangle, higher = thinner towards the tip).
#   color: effect_color of the weapon's projectile style, blur: softness of the edges (higher = softer),
#     intensity: share of color at the start.
#   lifetime: seconds, grow_from: start length as share of the full length.
#   wobble: max change of the width (0.15 = 15 %), wobble_speed: speed of the wavering in radians per second.
#   reference_radius: projectile radius these sizes are meant for; length, inset and width grow with larger projectiles.
#
# Gather (pieces flying into the muzzle while the projectile forms, timed by charge_time)
#   count, size in pixels (min, max), distance: start distance from the muzzle in pixels (min, max).
#   fade_in: share of charge_time in which the pieces fade in, opacity: 0 invisible to 1 opaque.
#   color: effect_color of the projectile style.
#
# Trail (soft puffs a bullet leaves behind in its own color, added onto the screen). Sizes grow with the bullet.
#   size: width of a puff as share of the bullet's diameter (before blurring).
#   blur: softness in pixels (higher = softer).
#   intensity: brightness of the trail at its start (independent of overlapping puffs).
#   lifetime: seconds, grow: change of size until it is gone (1 = double, -0.5 = half, so the trail gets thinner
#     towards its end).
#   interval: seconds between two puffs.
#   behind: distance behind the bullet's end as share of its radius (from the center, plus projectile_tail).
#   scatter: max sideways offset in pixels.

ANIMATION_DEFINITIONS = {
    # Blast
    "muzzle_blast": {
        "type": "blast",
        "length": 40,
        "inset": 15,
        "width": 14,
        "curve": 2,
        "blur": 4,
        "intensity": 0.65,
        "lifetime": 0.15,
        "grow_from": 0.4,
        "wobble": 0.15,
        "wobble_speed": 60,
        "reference_radius": 5,
    },

    # Gather
    "bullet_gather": {
        "type": "gather",
        "count": 5,
        "size": (2, 3),
        "distance": (15, 30),
        "fade_in": 0.3,
        "opacity": 0.5,
    },

    # Trail
    "bullet_trail": {
        "type": "trail",
        "size": 0.67,
        "blur": 3,
        "intensity": 0.25,
        "lifetime": 0.125,
        "grow": -0.5,
        "interval": 0.01,
        "behind": 1,
        "scatter": 2,
    },

    # Particles
    "bullet_impact": {
        "type": "particles",
        "count": 3,
        "size": (3, 4),
        "speed": (1000, 10000),
        "cluster_size": (1, 2),
        "cluster_spread": 10,
        "drag": 63,
        "rise": 0,
        "lifetime": 0.2,
        "inherit": 0.5,
        "burst_angle": (140, 180),
        "appear_delay": 0,
        "hold": 0.1,
        "core_count": 2,
        "core_angle": 180,
        "core_spread": 5,
    },
    "bullet_pierce": {
        "type": "particles",
        "count": 3,
        "size": (3, 4),
        "speed": (1000, 10000),
        "cluster_size": (1, 2),
        "cluster_spread": 10,
        "drag": 63,
        "rise": 0,
        "lifetime": 0.2,
        "inherit": 0.8,
        "burst_angle": (0, 30),
        "appear_delay": 0,
        "hold": 0.1,
        "core_count": 2,
        "core_angle": 0,
        "core_spread": 5,
    },
    "bullet_decay": {
        "type": "particles",
        "count": 8,
        "size": (2, 3),
        "speed": (10, 80),
        "cluster_size": (1, 1),
        "cluster_spread": 10,
        "drag": 8,
        "rise": 0,
        "lifetime": 0.3,
        "inherit": 0.15,
        "burst_angle": (40, 140),
        "appear_delay": 0,
        "hold": 0,
        "core_count": 0,
        "core_angle": 0,
        "core_spread": 0,
    },
    "crumble_small": {
        "type": "particles",
        "count": 8,
        "size": (4, 7),
        "speed": (80, 180),
        "cluster_size": (1, 3),
        "cluster_spread": 12,
        "drag": 4,
        "rise": 0,
        "lifetime": 0.8,
        "inherit": 0,
        "burst_angle": (0, 360),
        "appear_delay": 0,
        "hold": 0,
        "core_count": 0,
        "core_angle": 0,
        "core_spread": 0,
    },
    "crumble_medium": {
        "type": "particles",
        "count": 14,
        "size": (5, 9),
        "speed": (80, 200),
        "cluster_size": (1, 3),
        "cluster_spread": 12,
        "drag": 4,
        "rise": 0,
        "lifetime": 0.8,
        "inherit": 0,
        "burst_angle": (0, 360),
        "appear_delay": 0,
        "hold": 0,
        "core_count": 0,
        "core_angle": 0,
        "core_spread": 0,
    },
}
