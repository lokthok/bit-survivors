import pygame
from game.core.circleshape import CircleShape
from game import settings as s


class Shot(CircleShape):
    # Inherited from CircleShape:
    # - self.position          Vector2   Mittelpunkt in Weltkoordinaten
    # - self.velocity          Vector2   Geschwindigkeit
    # - self.radius            float     Radius der Hitbox (hier s.SHOT_RADIUS)
    # - collides_with(other)   method    Kreis-Kollision über Abstand der Mittelpunkte
    def __init__(self, x: float, y: float, target) -> None:
        super().__init__(x, y, s.SHOT_RADIUS)
        self.target = target
        self.target_position = target.position.copy()

    def draw(self, screen, offset):
        screen_pos = self.screen_position(offset)
        pygame.draw.circle(screen, "white", screen_pos, self.radius, s.LINE_WIDTH)

    def update(self, dt):
        if self.target.alive():                         # Gegner lebt noch?
            self.target_position = self.target.position.copy()   # Position nachführen
        direction = self.target_position - self.position
        step = s.PLAYER_SHOOT_SPEED * dt
        if direction.length() <= step:                  # Ziel in diesem Frame erreicht
            self.kill()
            return
        self.position += direction.normalize() * step