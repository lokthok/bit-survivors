# Effects that run on an event, e.g. on_death in an enemy's entry.
# Every effect is a function (owner, values): owner is the object the event happened to,
# values is the effect's entry. EFFECTS maps the name in "effect" to its function.
import random
import pygame
from game.data.animations import ANIMATION_DEFINITIONS
from game.objects.animation import Animation


def spawn(owner, values):
    # Creates count enemies of type enemy (count: random in the range, both ends included)
    # within spread pixels of the owner's position. They chase the owner's target.
    # Imported here, not at the top: enemy.py imports this file, a top-level import would be circular.
    from game.objects.enemy import Enemy

    for _ in range(random.randint(*values["count"])):
        offset = pygame.Vector2(random.uniform(0, values["spread"]), 0).rotate(random.uniform(0, 360))
        position = owner.position + offset
        Enemy(position.x, position.y, values["enemy"], owner.target)


def crumble(owner, values):
    # The owner falls apart into pieces in its own colors (core and border).
    # values["animation"]: name of a preset in ANIMATION_DEFINITIONS.
    Animation(owner.position, [owner.color, owner.border_color], ANIMATION_DEFINITIONS[values["animation"]])


EFFECTS = {
    "spawn": spawn,
    "crumble": crumble,
}
