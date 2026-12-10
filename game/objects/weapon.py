import pygame
from game import config as c
from game.data.weapon_data import WEAPON_DEFINITIONS, WEAPON_DEFAULTS
from game.systems.presets import get_preset
from game.objects.game_object import GameObject
from game.objects.projectile import PROJECTILES
from game.objects.charge_display import ChargeDisplay
from game.systems.combat import can_hit
from game.systems.shapes import SHAPES
from game.systems.definitions import with_defaults
from game.objects.blast import Blast
from game.systems.events import add_event


class Weapon:
    # Built from its entry in WEAPON_DEFINITIONS, on top of WEAPON_DEFAULTS. Handles timing, range and targets,
    # then creates projectiles of projectile_type.
    # Cycle: ready -> charging (charge_time) -> fire -> cooldown -> ready.
    # Drawing while charging (aim lines, forming projectile, gather pieces) is done by ChargeDisplay.
    def __init__(self, name, owner):
        # The complete definition (defaults plus entry); everything else reads it through self.definition.
        definition = with_defaults("weapon", name, WEAPON_DEFINITIONS[name], WEAPON_DEFAULTS)
        self.name = name
        self.definition = definition
        self.owner = owner
        self.projectile_class = PROJECTILES[definition["projectile_type"]]
        self.tags = set(definition["tags"])
        self.reach = set(definition["reach"])
        # line_of_sight: not checked yet, walls do not exist.
        self.line_of_sight = definition["line_of_sight"]
        self.damage = definition["damage"]
        self.range = definition["range"]
        self.charge_time = definition["charge_time"]
        self.stand_while_charging = definition["stand_while_charging"]
        self.cooldown = definition["cooldown"]
        self.projectile_count = definition["projectile_count"]
        self.debug_color = c.DEBUG_COLOR
        self.show_range = c.DEBUG_SHOW_WEAPON_RANGE
        self.muzzle_animation = definition["muzzle_animation"]
        self.muzzle_offset = definition["muzzle_offset"]
        shape_name = definition["projectile_shape"]
        self.projectile_radius = SHAPES[shape_name](**definition["projectile_shapes"][shape_name]).bounding_radius

        # False: switched off, starts no new cycle (no targets, no charging); a charge already running still fires
        self.active = True
        self.state = "ready"
        self.timer = 0
        self.chosen_targets = []
        self.display = ChargeDisplay(self)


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

        if self.state == "ready" and self.active:
            targets = self.select_targets()
            if targets:
                self.chosen_targets = targets
                self.state = "charging"
                self.timer = self.charge_time
                for target in targets:
                    add_event("target_selected", {
                        "owner": self.owner,
                        "weapon": self,
                        "target": target,
                        "charge_time": self.charge_time,
                    })
                self.display.start()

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


    def muzzle(self, target, drawn=False):
        # Muzzle position and shot direction towards target: muzzle_offset pixels from the owner's center
        # on the line to the target. Recalculated on every call, so it follows owner and target.
        # drawn: use the drawn (interpolated) positions, for effects; the logic uses the real ones.
        point = target.drawn_position() if drawn else target.position
        return self.muzzle_towards(point, drawn)


    def muzzle_towards(self, point, drawn=False):
        # Like muzzle(), towards any point in the world (e.g. a flying bullet).
        origin = self.owner.drawn_position() if drawn else self.owner.position
        direction = point - origin
        if direction.length() == 0:
            direction = pygame.Vector2(0, -1)
        else:
            direction = direction.normalize()
        position = origin + self.muzzle_offset * direction
        return position, direction


    def fire(self):
        for target in self.chosen_targets:
            if target.alive():
                # Blast first: on the same layer, what is created first is drawn first, so the projectile lies above it
                blast = None
                if self.muzzle_animation is not None:
                    blast = Blast(self, target, get_preset(self.muzzle_animation, "blast"))
                projectile = self.projectile_class(self, target)
                add_event("fired", {
                    "owner": self.owner,
                    "weapon": self,
                    "target": target,
                    "projectile": projectile,
                })
                if blast is not None:
                    blast.follow(projectile)
        self.chosen_targets = []


    def draw(self, screen, offset):
        # Below the objects, see ChargeDisplay.draw()
        self.display.draw(screen, offset)


    def draw_front(self, screen, offset):
        # Above the objects, see ChargeDisplay.draw_front()
        self.display.draw_front(screen, offset)


    def draw_debug(self, screen, offset):
        if self.show_range:
            pygame.draw.circle(screen, self.debug_color, self.owner.position + offset, self.range, 1)
