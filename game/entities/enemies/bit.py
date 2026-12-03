import pygame
from game import settings as s
from game.entities.enemies.enemy import Enemy
from game.core.shapes import Rectangle


class Bit(Enemy):
    # Inherited from Enemy:
    # - self.position                Vector2     center in world coordinates
    # - self.shape                   Rectangle   hitbox without position (passed in on creation)
    # - self.health                  float       remaining health
    # - collides_with(other)         method      forwards to self.shape with self.position
    # - take_damage(amount, source)  method      subtracts amount, calls die() at zero or below
    # - die()                        method      removes the enemy from all groups
    def __init__(self, x: float, y: float, target) -> None:
        super().__init__(x, y, Rectangle(s.BIT_SIZE, s.BIT_SIZE), s.BIT_HEALTH)
        self.target = target
        self.push_radius = s.BIT_SIZE / 2


    def update(self, dt):
        vector = self.target.position - self.position
        if vector.length() == 0:
            return
        direction = vector.normalize()
        step = direction * dt * s.BIT_SPEED
        self.position += step


    def draw(self, screen, offset):
        screen_pos = self.shape.get_rect(self.position).move(offset)
        pygame.draw.rect(screen, s.BIT_COLOR, screen_pos)
        pygame.draw.rect(screen, s.BIT_BORDER_COLOR, screen_pos, s.LINE_WIDTH)