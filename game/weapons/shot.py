import pygame
from game.core.circleshape import CircleShape
from game import settings as s


class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, s.SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, s.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt