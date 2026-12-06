# Animation presets. Key: preset name. Effects name a preset, Animation builds itself from its entry.
# count: number of pieces, size: edge length in pixels (min, max), speed: start speed in px/s (min, max),
# cluster_size: pieces per cluster (min, max), cluster_spread: max angle between pieces of a cluster in degrees,
# drag: braking per second (higher stops sooner), rise: upward acceleration in px/s², lifetime: seconds until gone.

ANIMATION_DEFINITIONS = {
    "crumble_small": {
        "count": 8,
        "size": (4, 7),
        "speed": (80, 180),
        "cluster_size": (1, 3),
        "cluster_spread": 12,
        "drag": 4,
        "rise": 0,
        "lifetime": 0.8,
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
    },
}
