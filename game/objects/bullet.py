import pygame
from game import settings as s
from game.objects.game_object import GameObject
from game.systems.shapes import Circle


class Bullet(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               Circle    hitbox without position
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    forwards to self.shape with self.position
    def __init__(self, x: float, y: float, target, damage) -> None:
        super().__init__(x, y, Circle(s.BULLET_RADIUS))
        self.target = target
        self.target_position = target.position.copy()
        self.damage = damage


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
        pygame.draw.circle(screen, s.BULLET_COLOR, screen_pos, self.shape.radius)
