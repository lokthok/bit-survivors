import pygame
from game.core.circleshape import CircleShape
from game import settings as s
import random


class Asteroid(CircleShape):
    # Inherited from CircleShape:
    # - self.position          Vector2   Mittelpunkt in Weltkoordinaten
    # - self.velocity          Vector2   Geschwindigkeit
    # - self.radius            float     Radius der Hitbox (beim Erzeugen übergeben)
    # - collides_with(other)   method    Kreis-Kollision über Abstand der Mittelpunkte
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    def draw(self, screen, offset):
        screen_pos = self.screen_position(offset)
        pygame.draw.circle(screen, "white", screen_pos, self.radius, s.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= s.ASTEROID_MIN_RADIUS:
            return
        

        angle = random.uniform(20, 50)
        vec1 = self.velocity.rotate(angle)
        vec2 = self.velocity.rotate(-angle)
        new_radius = self.radius - s.ASTEROID_MIN_RADIUS
        
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid1.velocity = vec1 * s.ASTEROID_SPEED_INCREASE
        asteroid2.velocity = vec2 * s.ASTEROID_SPEED_INCREASE