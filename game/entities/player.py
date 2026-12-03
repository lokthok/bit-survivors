import math
import pygame
from game.core.circleshape import CircleShape
from game import settings as s


class Player(CircleShape):
    # Inherited from CircleShape:
    # - self.position            Vector2   center in world coordinates
    # - self.velocity            Vector2   velocity
    # - self.radius              float     hitbox radius (passed in on creation)
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    circle collision via distance between centers
    _layer = 1

    def __init__(self, x, y, bounds):
        super().__init__(x, y, s.PLAYER_RADIUS)
        self.corner_distance = self.radius / math.cos(math.radians(30))
        self.pointer_gap = s.PLAYER_POINTER_GAP
        self.supersampling = s.PLAYER_SUPERSAMPLING
        self.layer_size = math.ceil(2 * (self.corner_distance + self.pointer_gap + 2 * s.LINE_WIDTH))
        self.facing = pygame.Vector2(0, -1)
        self.bounds = bounds
        self.weapons = []


    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        facing = self.get_facing(keys)
        if facing != (0, 0):
            facing = facing.normalize()
            self.facing = facing
            self.move(dt)

        for weapon in self.weapons:
            weapon.update(dt)


    def draw(self, screen, offset):
        # Draw large, scale down, smooth
        big_size = self.layer_size * self.supersampling
        exact = self.position + offset
        rounded = pygame.Vector2(round(exact.x), round(exact.y))
        center = pygame.Vector2(big_size / 2, big_size / 2) + (exact - rounded) * self.supersampling

        layer = pygame.Surface((big_size, big_size), pygame.SRCALPHA)
        self.draw_shape(layer, center, self.supersampling)
        small = pygame.transform.smoothscale(layer, (self.layer_size, self.layer_size))
        screen.blit(small, small.get_rect(center=rounded))


    def draw_shape(self, surface, center, scale):
        # Body
        corners = [center + self.facing.rotate(60 * i) * self.corner_distance * scale for i in range(6)]
        tip = corners[0]
        width = s.LINE_WIDTH * scale
        pygame.draw.polygon(surface, s.PLAYER_COLOR, corners)
        pygame.draw.polygon(surface, s.PLAYER_BORDER_COLOR, corners, width)
        pygame.draw.lines(surface, s.PLAYER_TIP_COLOR, False, [corners[5], tip, corners[1]], width)

        # Direction indicator
        pointer_tip = tip + self.facing * self.pointer_gap * scale
        left_end = pointer_tip + (corners[5] - tip) / 2
        right_end = pointer_tip + (corners[1] - tip) / 2
        pygame.draw.lines(surface, s.PLAYER_TIP_COLOR, False, [left_end, pointer_tip, right_end], width)


    def draw_debug(self, screen, offset):
        for weapon in self.weapons:
            weapon.draw_debug(screen, offset)


    def get_facing(self, keys) -> pygame.Vector2:
        facing = pygame.Vector2(
            keys[pygame.K_d] - keys[pygame.K_a],
            keys[pygame.K_s] - keys[pygame.K_w],
        )
        return facing


    def move(self, dt: float) -> None:
        speed_vector = self.facing * s.PLAYER_SPEED * dt
        self.position += speed_vector
        self.position.x = pygame.math.clamp(self.position.x, self.bounds.left + self.radius, self.bounds.right - self.radius)
        self.position.y = pygame.math.clamp(self.position.y, self.bounds.top + self.radius, self.bounds.bottom - self.radius)
