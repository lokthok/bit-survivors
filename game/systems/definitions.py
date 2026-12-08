# Builds a complete definition from an entry in data/ and its defaults.
# The defaults list every key an entry may use, in a fixed order. An entry only names what differs;
# with_defaults() puts it on top of the defaults. A default of REQUIRED means: no default, every entry
# must name this key. Unknown keys (typos) and missing required keys stop the game at once with a
# clear message, instead of a silently used default or a KeyError somewhere later.

REQUIRED = "<required>"


def with_defaults(kind, name, entry, defaults):
    # kind and name only appear in the error message, e.g. weapon "enemy_rifle".
    unknown = sorted(set(entry) - set(defaults))
    if unknown:
        raise ValueError(f'{kind} "{name}": unknown keys {unknown}')
    missing = [key for key, value in defaults.items() if value == REQUIRED and key not in entry]
    if missing:
        raise ValueError(f'{kind} "{name}": missing required keys {missing}')
    return {**defaults, **entry}
