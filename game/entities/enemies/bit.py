import pygame
from game.core.rectangleshape import RectangleShape
from game import settings as s


class Bit(RectangleShape):
    def __init__(self, x: float, y: float, target) -> None:
        super().__init__(x, y, s.BIT_SIZE, s.BIT_SIZE)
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
        screen_pos = self.get_rect().move(offset)
        pygame.draw.rect(screen, s.BIT_COLOR, screen_pos)
        pygame.draw.rect(screen, s.BIT_BORDER_COLOR, screen_pos, s.LINE_WIDTH)