# Animation presets. Key: preset name. Effects name a preset, Animation builds itself from its entry.
# count: number of pieces, size: edge length in pixels (min, max), speed: start speed in px/s (min, max),
# cluster_size: pieces per cluster (min, max), cluster_spread: max angle between pieces of a cluster in degrees,
# drag: braking per second (higher stops sooner), rise: upward acceleration in px/s², lifetime: seconds until gone,
# inherit: share of the source's own velocity the pieces keep (0 = burst in place, 1 = keep flying along),
# burst_angle: (min, max) direction of the clusters in degrees relative to the source's movement, randomly to
# the left or right; (0, 360) all around, (60, 120) sideways, (150, 180) backwards.

ANIMATION_DEFINITIONS = {
    "bullet_decay": {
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
    },
    "crumble_small": {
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
    },
    "crumble_medium": {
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
    },
}
