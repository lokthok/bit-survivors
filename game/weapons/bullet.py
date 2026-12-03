import pygame
from game.core.circleshape import CircleShape
from game import settings as s


class Bullet(CircleShape):
    def __init__(self, x: float, y: float, target) -> None:
        super().__init__(x, y, s.BULLET_RADIUS)
        self.target = target
        self.target_position = target.position.copy()


    def update(self, dt):
        if self.target.alive():
            self.target_position = self.target.position.copy()
        direction = self.target_position - self.position
        step = s.BULLET_SPEED * dt
        if direction.length() <= step:
            self.kill()
            return
        self.position += direction.normalize() * step


    def draw(self, screen, offset):
        screen_pos = self.screen_position(offset)
        pygame.draw.circle(screen, "white", screen_pos, self.radius)
