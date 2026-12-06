import pygame
from game import config as c
from game.data.weapons import WEAPON_DEFINITIONS
from game.objects.game_object import GameObject
from game.objects.projectile import PROJECTILES
from game.systems.combat import can_hit


class Weapon:
    # Built from its entry in WEAPON_DEFINITIONS. Handles timing, range and targets,
    # then creates projectiles of projectile_type.
    # Cycle: ready -> charging (charge_time) -> fire -> cooldown -> ready.
    def __init__(self, name, owner):
        definition = WEAPON_DEFINITIONS[name]
        self.name = name
        self.definition = definition
        self.owner = owner
        self.projectile_class = PROJECTILES[definition["projectile_type"]]
        self.tags = set(definition["tags"])
        self.reach = set(definition["reach"])
        self.line_of_sight = definition["line_of_sight"]    # not checked yet, walls do not exist
        self.damage = definition["damage"]
        self.range = definition["range"]
        self.charge_time = definition["charge_time"]
        self.stand_while_charging = definition["stand_while_charging"]
        self.cooldown = definition["cooldown"]
        self.projectile_count = definition["projectile_count"]
        self.debug_color = c.DEBUG_COLOR
        self.aim_line = definition["aim_line"]
        self.aim_line_color = definition["aim_line_color"]

        self.state = "ready"
        self.timer = 0
        self.chosen_targets = []


    @property
    def target_tags(self):
        # The weapon hits what its owner may hit
        return self.owner.target_tags


    def is_rooting(self):
        # True while charging a weapon that keeps its owner standing still
        return self.state == "charging" and self.stand_while_charging


    def update(self, dt):
        if self.state == "cooldown":
            self.timer -= dt
            if self.timer <= 0:
                self.state = "ready"

        if self.state == "ready":
            targets = self.select_targets()
            if targets:
                self.chosen_targets = targets
                self.state = "charging"
                self.timer = self.charge_time

        if self.state == "charging":
            self.timer -= dt
            if self.timer <= 0:
                self.fire()
                self.state = "cooldown"
                self.timer = self.cooldown


    def select_targets(self):
        # Valid targets in range, closest first, at most projectile_count
        in_range = [
            target for target in GameObject.all_objects
            if can_hit(self, target)
            and self.owner.position.distance_squared_to(target.position) <= self.range ** 2
        ]
        in_range.sort(key=lambda target: self.owner.position.distance_squared_to(target.position))
        return in_range[:self.projectile_count]


    def fire(self):
        for target in self.chosen_targets:
            if target.alive():
                self.projectile_class(self, target)
        self.chosen_targets = []


    def draw(self, screen, offset):
        if self.aim_line and self.state == "charging":
            for target in self.chosen_targets:
                pygame.draw.line(screen, self.aim_line_color, self.owner.position + offset, target.position + offset, 1)

    def draw_debug(self, screen, offset):
        pygame.draw.circle(screen, self.debug_color, self.owner.position + offset, self.range, 1)
