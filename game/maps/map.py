import pygame
from game.core.rectangleshape import RectangleShape
from game import settings as s


class Map(RectangleShape):
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        super().__init__(x, y, width, height)


    def draw(self, screen):
        pygame.draw.rect(screen, "orange", self.rect, s.LINE_WIDTH)
