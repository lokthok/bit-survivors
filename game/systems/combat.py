# Combat rules for every object that can be hit, take damage, heal and die: player, enemies and anything
# that comes later. The rules work only with attributes, never with the type of an object:
#   health, max_health        current and highest health
#   immortal                  refill to max_health at 0 instead of dying
#   invulnerable_time         seconds without damage after a hit, invulnerable_timer counts them down
#   hit_time                  set to 0 on a hit; objects that draw a hit flash run it from there
#   on_death                  effects when it dies (EFFECTS in systems/effects.py)
#   remove_on_death           True: leaves the game after its death effects
# Every result is reported as an event. See docs/architecture.md, sections Tags, Trefferablauf, Ereignisse.

from game.systems.effects import EFFECTS
from game.systems.events import add_event


def can_hit(attacker, target):
    # attacker: weapon or projectile with owner, tags, target_tags, reach
    if target is attacker or target is getattr(attacker, "owner", None):
        return False

    tags = getattr(target, "tags", None)
    if not tags:
        return False

    # Faction: does the owner want to hit the target?
    if attacker.target_tags.isdisjoint(tags):
        return False

    # Layer: can the weapon reach the target?
    layer = "flying" if getattr(target, "flying", False) else "grounded"
    if layer not in attacker.reach:
        return False

    # Immunity: is the target immune to the attack type?
    return attacker.tags.isdisjoint(getattr(target, "immunities", set()))


def check_hits(projectiles, objects):
    # Central hit check, once per frame: every projectile against every object.
    # The rule decides (can_hit), the projectile reacts (on_hit), the target takes the damage.
    for projectile in list(projectiles):
        if projectile.harmless:
            continue
        for target in list(objects):
            if not projectile.alive():
                break
            # Skip targets killed earlier in this frame
            if not target.alive():
                continue
            if target in projectile.hit_targets:
                continue
            if can_hit(projectile, target) and projectile.collides_with(target):
                projectile.on_hit(target)


def take_damage(target, amount, source):
    # Damage from any source (projectile, later zones, effects). source: what caused it.
    if target.invulnerable_timer > 0:
        add_event("hit_ignored", {
            "target": target,
            "amount": amount,
            "source": source,
            "reason": "invulnerable",
        })
        return
    target.health = max(target.health - amount, 0)
    add_event("hit", {
        "target": target,
        "amount": amount,
        "source": source,
        "health": target.health,
    })
    # Start the hit flash, or restart it if it is still running
    target.hit_time = 0
    target.invulnerable_timer = target.invulnerable_time
    if target.health <= 0:
        if target.immortal:
            target.health = target.max_health
            add_event("refilled", {
                "target": target,
                "health": target.health,
                "reason": "immortal",
            })
        else:
            die(target)


def heal(target, amount):
    # amount in the event: what was actually gained, never above max_health
    before = target.health
    target.health = min(target.health + amount, target.max_health)
    add_event("healed", {
        "target": target,
        "amount": target.health - before,
        "health": target.health,
    })


def die(target):
    # Runs the effects from on_death, then leaves the game if remove_on_death is set.
    add_event("died", {
        "target": target,
    })
    for effect in target.on_death:
        EFFECTS[effect["effect"]](target, effect)
    if target.remove_on_death:
        target.kill()
