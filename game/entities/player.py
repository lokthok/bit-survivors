import math
import pygame
from game.core.circleshape import CircleShape
from game import settings as s


class Player(CircleShape):
    def __init__(self, x, y, bounds):
        super().__init__(x, y, s.PLAYER_RADIUS)
        self.corner_distance = self.radius / math.cos(math.radians(30))
        self.pointer_gap = s.PLAYER_POINTER_GAP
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
        # Körper
        corners = self.hexagon(offset)
        tip = corners[0]
        pygame.draw.polygon(screen, s.PLAYER_COLOR, corners)
        pygame.draw.polygon(screen, s.PLAYER_BORDER_COLOR, corners, s.LINE_WIDTH)
        pygame.draw.lines(screen, s.PLAYER_TIP_COLOR, False, [corners[5], tip, corners[1]], s.LINE_WIDTH)

        # Richtungsanzeige
        pointer_tip = tip + self.facing * self.pointer_gap
        left_end = pointer_tip + (corners[5] - tip) / 2
        right_end = pointer_tip + (corners[1] - tip) / 2
        pygame.draw.lines(screen, s.PLAYER_TIP_COLOR, False, [left_end, pointer_tip, right_end], s.LINE_WIDTH)


    def hexagon(self, offset) -> list[pygame.Vector2]:
        center = self.screen_position(offset)
        return [center + self.facing.rotate(60 * i) * self.corner_distance for i in range(6)]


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
