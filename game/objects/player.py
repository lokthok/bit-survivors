import math
import pygame
from game import config as c
from game.data.player_data import PLAYER_DEFINITION, PLAYER_DEFAULTS
from game.objects.game_object import GameObject
from game.objects.weapon import Weapon
from game.systems.shapes import SHAPES
from game.systems.definitions import with_defaults
from game.systems.events import add_event


class Player(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               Circle    hitbox without position
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    forwards to self.shape with self.position
    _layer = 1

    def __init__(self, x, y, bounds):
        # The complete definition (defaults plus entry), see PLAYER_DEFAULTS.
        definition = with_defaults("player", "player", PLAYER_DEFINITION, PLAYER_DEFAULTS)
        shape_name = definition["shape"]
        super().__init__(x, y, SHAPES[shape_name](**definition["shapes"][shape_name]))
        self.definition = definition
        self.bounds = bounds
        # Movement
        # facing: movement direction, changes at once (8 directions).
        # look: drawn direction, follows facing at turn_speed, so the player turns smoothly.
        # last_move: actual movement in the last frame.
        self.facing = pygame.Vector2(0, -1)
        self.look = pygame.Vector2(0, -1)
        # previous_look: look before the current logic step. drawn_look: between both, for interpolated drawing.
        self.previous_look = self.look.copy()
        self.drawn_look = self.look.copy()
        self.turn_speed = definition["turn_speed"]
        self.speed = definition["speed"]
        self.last_move = pygame.Vector2(0, 0)

        # Combat
        self.max_health = definition["max_health"]
        self.health = self.max_health
        self.invulnerable_time = definition["invulnerable_time"]
        self.invulnerable_timer = 0
        self.flying = definition["flying"]
        self.tags = set(definition["tags"])
        self.target_tags = set(definition["target_tags"])
        self.immunities = set(definition["immunities"])
        self.weapons = [Weapon(weapon_name, self) for weapon_name in definition["weapons"]]

        # Body
        self.color = definition["color"]
        self.border_color = definition["border_color"]
        self.tip_color = definition["tip_color"]
        self.line_width = definition["line_width"]
        self.bumper_width = definition["bumper_width"]
        self.bumper_color = definition["bumper_color"]
        self.bumper_shorten = definition["bumper_shorten"]
        self.supersampling = c.PLAYER_SUPERSAMPLING
        self.corner_distance = self.shape.radius / math.cos(math.radians(30))
        self.layer_size = math.ceil(2 * (self.corner_distance + 2 * self.line_width))

        # Health display, always 5 segments: 4 on the sides plus the core
        self.player_health_core_radius = definition["health_core_radius"]
        self.player_health_gap = definition["health_gap"]
        self.player_health_segments = 5
        self.health_color = definition["health_color"]
        self.health_border_color = definition["health_border_color"]
        self.health_empty_color = definition["health_empty_color"]
        self.health_empty_border_color = definition["health_empty_border_color"]


    def update(self, dt: float) -> None:
        self.previous_look = self.look.copy()
        self.invulnerable_timer -= dt
        self.last_move = pygame.Vector2(0, 0)
        keys = pygame.key.get_pressed()
        facing = self.get_facing(keys)
        if facing != (0, 0):
            facing = facing.normalize()
            self.facing = facing
            self.move(dt)
        self.turn_look(dt)
        self.velocity = self.last_move / dt if dt > 0 else pygame.Vector2(0, 0)

        for weapon in self.weapons:
            weapon.update(dt)


    def draw(self, screen, offset):
        # Draw large, scale down, smooth
        big_size = self.layer_size * self.supersampling
        # Turn by the same share of the last step as the position, the shorter way round
        turn = (self.previous_look.angle_to(self.look) + 180) % 360 - 180
        self.drawn_look = self.previous_look.rotate(turn * GameObject.interpolation)
        exact = self.drawn_position() + offset
        rounded = pygame.Vector2(round(exact.x), round(exact.y))
        center = pygame.Vector2(big_size / 2, big_size / 2) + (exact - rounded) * self.supersampling

        layer = pygame.Surface((big_size, big_size), pygame.SRCALPHA)
        self.draw_shape(layer, center, self.supersampling)
        self.draw_health(layer, center, self.supersampling)
        small = pygame.transform.smoothscale(layer, (self.layer_size, self.layer_size))
        screen.blit(small, small.get_rect(center=rounded))


    def draw_shape(self, surface, center, scale):
        # Body
        pygame.draw.polygon(surface, self.border_color, self.get_corners(center, scale, self.shape.radius))
        pygame.draw.polygon(surface, self.color, self.get_corners(center, scale, self.shape.radius - self.line_width))

        # Bumper
        outer = self.shape.radius - self.line_width / 2 + self.bumper_width / 2
        points = self.get_front_points(center, scale, outer, self.bumper_width, self.corner_distance - self.bumper_shorten)
        pygame.draw.polygon(surface, self.bumper_color, points)

        # Direction indicator
        length = self.corner_distance - self.bumper_shorten - 2 * self.line_width
        points = self.get_front_points(center, scale, self.shape.radius, self.line_width, length)
        pygame.draw.polygon(surface, self.tip_color, points)


    def draw_health(self, surface, center, scale):
        filled = math.ceil(max(self.health, 0) / self.max_health * self.player_health_segments)

        # Segments
        for i in range(1, 5):
            fill_color, border_color = self.get_health_colors(i < filled)
            pygame.draw.polygon(surface, border_color, self.get_segment_points(center, scale, i, 0))
            pygame.draw.polygon(surface, fill_color, self.get_segment_points(center, scale, i, self.line_width))

        # Core
        fill_color, border_color = self.get_health_colors(filled > 0)
        pygame.draw.circle(surface, border_color, center, self.player_health_core_radius * scale)
        pygame.draw.circle(surface, fill_color, center, (self.player_health_core_radius - self.line_width) * scale)


    def get_health_colors(self, is_filled):
        if is_filled:
            return self.health_color, self.health_border_color
        return self.health_empty_color, self.health_empty_border_color


    def get_corners(self, center, scale, inradius):
        distance = inradius / math.cos(math.radians(30))
        return [center + self.drawn_look.rotate(60 * i) * distance * scale for i in range(6)]


    def get_front_points(self, center, scale, outer, thickness, length):
        inner = outer - thickness
        end = length - outer * math.tan(math.radians(30))

        ends_outer = []
        ends_inner = []
        for side in (1, -1):
            normal = self.drawn_look.rotate(30 * side)
            tangent = normal.rotate(90 * side)
            end_outer = normal * outer + tangent * end
            end_inner = end_outer * inner / outer
            ends_outer.append(center + end_outer * scale)
            ends_inner.append(center + end_inner * scale)

        tip_outer = center + self.drawn_look * outer / math.cos(math.radians(30)) * scale
        tip_inner = center + self.drawn_look * inner / math.cos(math.radians(30)) * scale
        return [ends_outer[0], tip_outer, ends_outer[1], ends_inner[1], tip_inner, ends_inner[0]]


    def get_segment_points(self, center, scale, i, inset):
        normal = self.drawn_look.rotate(60 * i + 30)
        tangent = normal.rotate(90)

        # Distances from the center
        outer = self.shape.radius - self.line_width - self.player_health_gap - inset
        inner = self.player_health_core_radius + self.player_health_gap + inset
        offset = self.player_health_gap / 2 + inset

        # Outer edge
        side = (outer * math.sin(math.radians(30)) - offset) / math.cos(math.radians(30))
        points = [
            center + (normal * outer + tangent * side) * scale,
            center + (normal * outer - tangent * side) * scale,
        ]

        # Inner arc around the core
        arc = 30 - math.degrees(math.atan2(offset, math.sqrt(inner ** 2 - offset ** 2)))
        steps = 8
        for step in range(steps + 1):
            angle = -arc + 2 * arc * step / steps
            points.append(center + normal.rotate(angle) * inner * scale)
        return points


    def draw_debug(self, screen, offset):
        for weapon in self.weapons:
            weapon.draw_debug(screen, offset)


    def take_damage(self, amount, source):
        if self.invulnerable_timer > 0:
            add_event("hit_ignored", {
                "target": self,
                "amount": amount,
                "source": source,
                "reason": "invulnerable",
            })
            return
        self.health = max(self.health - amount, 0)
        add_event("hit", {
            "target": self,
            "amount": amount,
            "source": source,
            "health": self.health,
        })
        self.invulnerable_timer = self.invulnerable_time
        if self.health <= 0:
            self.die()


    def die(self):
        add_event("died", {
            "target": self,
        })
        print("Game over!")


    def heal(self, amount):
        before = self.health
        self.health = min(self.health + amount, self.max_health)
        add_event("healed", {
            "target": self,
            "amount": self.health - before,
            "health": self.health,
        })


    def turn_look(self, dt):
        # Turns the drawn direction towards the movement direction by at most turn_speed * dt degrees,
        # the shorter way round. Only the look changes; movement and hitbox do not depend on it.
        angle = self.look.angle_to(self.facing)
        if angle > 180:
            angle -= 360
        if angle < -180:
            angle += 360
        max_turn = self.turn_speed * dt
        self.look.rotate_ip(max(-max_turn, min(angle, max_turn)))


    def get_facing(self, keys) -> pygame.Vector2:
        facing = pygame.Vector2(
            keys[pygame.K_d] - keys[pygame.K_a],
            keys[pygame.K_s] - keys[pygame.K_w],
        )
        return facing


    def move(self, dt: float) -> None:
        start = self.position.copy()
        self.position += self.facing * self.speed * dt
        self.clamp_to_bounds()
        self.last_move = self.position - start


    def clamp_to_bounds(self):
        self.position.x = pygame.math.clamp(self.position.x, self.bounds.left + self.shape.radius, self.bounds.right - self.shape.radius)
        self.position.y = pygame.math.clamp(self.position.y, self.bounds.top + self.shape.radius, self.bounds.bottom - self.shape.radius)
