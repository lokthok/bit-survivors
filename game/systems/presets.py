# Access to named looks in data/: animation presets (get_preset) and projectile styles (get_style).
# Both put the entry on top of its defaults (with_defaults, systems/definitions.py), so code always
# gets the complete set of values.
#
# Animation presets in ANIMATION_DEFINITIONS (data/animation_data.py).
# Every preset names its type: which effect can draw it. The presets of different types have different values
# (particles: count, speed ...; blast: length, curve ...), so a preset only fits the effect of its own type.
# get_preset() checks this, so a wrong name in an entry fails at once with a clear message
# instead of a KeyError somewhere inside the effect.
#
# Types and the code that draws them:
#   "particles"  Animation (objects/animation.py): crumbling, decay, impact
#   "blast"      Blast (objects/blast.py): pressure wave at the muzzle
#   "gather"     ChargeDisplay.draw_gather() (objects/charge_display.py): pieces flying into the muzzle while charging
#   "trail"      Haze (objects/haze.py), placed by Bullet.leave_trail(): soft puffs behind a bullet

from game.data.animation_data import ANIMATION_DEFINITIONS, ANIMATION_DEFAULTS
from game.data.projectile_style_data import PROJECTILE_STYLES, PROJECTILE_STYLE_DEFAULTS
from game.systems.definitions import with_defaults

ANIMATION_TYPES = ("particles", "blast", "gather", "trail")


def get_preset(name, animation_type):
    values = ANIMATION_DEFINITIONS[name]
    if values["type"] != animation_type:
        raise ValueError(f'Animation preset "{name}" is of type "{values["type"]}", but a "{animation_type}" preset is needed here')
    return with_defaults("animation", name, values, ANIMATION_DEFAULTS[animation_type])


def get_style(name):
    # Projectile style from PROJECTILE_STYLES (data/projectile_style_data.py), on top of its defaults.
    return with_defaults("projectile style", name, PROJECTILE_STYLES[name], PROJECTILE_STYLE_DEFAULTS)
