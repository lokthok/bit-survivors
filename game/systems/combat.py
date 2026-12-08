# Hit rules. See docs/architecture.md, section Tags.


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
