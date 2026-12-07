import random
import pygame
import pygame.gfxdraw
from game import config as c
from game.data.weapons import WEAPON_DEFINITIONS
from game.systems.presets import get_preset
from game.data.projectiles import PROJECTILE_STYLES
from game.objects.game_object import GameObject
from game.objects.projectile import PROJECTILES, get_projectile_image
from game.systems.combat import can_hit
from game.systems.shapes import SHAPES
from game.objects.blast import Blast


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
        self.aim_line_colors = definition["aim_line_colors"]
        self.aim_line_width = definition["aim_line_width"]
        self.muzzle_animation = definition["muzzle_animation"]
        self.muzzle_offset = definition["muzzle_offset"]
        self.charge_animation = definition["charge_animation"]
        shape_name = definition["projectile_shape"]
        self.projectile_radius = SHAPES[shape_name](**definition["projectile_shapes"][shape_name]).bounding_radius

        self.state = "ready"
        self.timer = 0
        self.chosen_targets = []
        self.gather_pieces = []    # per chosen target: list of (start offset from the muzzle, image)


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
                self.start_gather()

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


    def muzzle(self, target):
        # Muzzle position and shot direction towards target: muzzle_offset pixels from the owner's center
        # on the line to the target. Recalculated on every call, so it follows owner and target.
        return self.muzzle_towards(target.position)


    def muzzle_towards(self, point):
        # Like muzzle(), towards any point in the world (e.g. a flying bullet).
        direction = point - self.owner.position
        if direction.length() == 0:
            direction = pygame.Vector2(0, -1)
        else:
            direction = direction.normalize()
        position = self.owner.position + self.muzzle_offset * direction
        return position, direction


    def start_gather(self):
        # Pieces for every chosen target, each at a random angle and distance around the muzzle.
        # Only their offsets are stored: the muzzle moves, the pieces are drawn relative to it.
        self.gather_pieces = []
        if self.charge_animation is None:
            return
        values = get_preset(self.charge_animation, "gather")
        for _ in self.chosen_targets:
            pieces = []
            for _ in range(values["count"]):
                start = pygame.Vector2(random.uniform(*values["distance"]), 0).rotate(random.uniform(0, 360))
                size = random.randint(*values["size"])
                image = pygame.Surface((size, size))
                image.fill(PROJECTILE_STYLES[self.definition["projectile_style"]]["effect_color"])
                pieces.append((start, image))
            self.gather_pieces.append(pieces)


    def fire(self):
        for target in self.chosen_targets:
            if target.alive():
                # Blast first: on the same layer, what is created first is drawn first, so the projectile lies above it
                blast = None
                if self.muzzle_animation != None:
                    blast = Blast(self, target, get_preset(self.muzzle_animation, "blast"))
                projectile = self.projectile_class(self, target)
                if blast is not None:
                    blast.follow(projectile)
        self.chosen_targets = []


    def draw(self, screen, offset):
        # Below everything else: aim lines.
        if self.aim_line and self.state == "charging":
            for target in self.chosen_targets:
                self.draw_aim_line(screen, offset, target)


    AIM_GLOW = ((3, 50), (1, 100))    # aim line layers: (width as multiple of aim_line_width, opacity), wide and faint first

    def draw_aim_line(self, screen, offset, target):
        # Long, thin rectangles from the owner to the target, not a line: filled shapes with smoothed edges.
        # A wide, faint one below a narrow, strong one looks soft without blurring every frame.
        # The color goes from the first to the second of aim_line_colors while charging (e.g. yellow to red).
        start = self.owner.position + offset
        end = target.position + offset
        along = end - start
        if along.length() == 0:
            return
        progress = 1 - self.timer / self.charge_time if self.charge_time > 0 else 1
        first, second = self.aim_line_colors
        color = [round(a + (b - a) * progress) for a, b in zip(first, second)]
        for width_factor, opacity in self.AIM_GLOW:
            side = along.normalize().rotate(90) * (self.aim_line_width * width_factor / 2)
            points = [(round(p.x), round(p.y)) for p in (start + side, end + side, end - side, start - side)]
            pygame.gfxdraw.filled_polygon(screen, points, (*color, opacity))
            pygame.gfxdraw.aapolygon(screen, points, (*color, opacity))


    def draw_front(self, screen, offset):
        # Above the objects: the projectile forming at the muzzle, so the owner does not cover it.
        if self.charge_animation is not None and self.state == "charging" and self.charge_time > 0:
            for target, pieces in zip(self.chosen_targets, self.gather_pieces):
                self.draw_gather(screen, offset, target, pieces)
                self.draw_forming(screen, offset, target)


    def draw_gather(self, screen, offset, target, pieces):
        # Pieces fade in around the muzzle and fly into it, arriving when charging is done.
        progress = 1 - self.timer / self.charge_time
        values = get_preset(self.charge_animation, "gather")
        fade_in = values["fade_in"]
        visible = 1 if fade_in <= 0 else min(progress / fade_in, 1)
        alpha = round(255 * values["opacity"] * visible)
        muzzle, _ = self.muzzle(target)
        for start, image in pieces:
            position = muzzle + start * (1 - progress)
            center = pygame.Vector2(round(position.x), round(position.y)) + offset
            image.set_alpha(alpha)
            screen.blit(image, image.get_rect(center=center))


    def draw_forming(self, screen, offset, target):
        # The projectile forming at the muzzle while charging: grows from nothing to full size.
        # Only a drawing, no hitbox. The muzzle follows owner and target every frame.
        progress = 1 - self.timer / self.charge_time
        position, direction = self.muzzle(target)
        image = get_projectile_image(self.definition, max(progress, 0.01), direction)
        center = pygame.Vector2(round(position.x), round(position.y)) + offset
        screen.blit(image, image.get_rect(center=center))

    def draw_debug(self, screen, offset):
        pygame.draw.circle(screen, self.debug_color, self.owner.position + offset, self.range, 1)
