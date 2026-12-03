import pygame
from game.core.rectangleshape import RectangleShape
from game import settings as s


class Map(RectangleShape):
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        super().__init__(x, y, width, height)


    def draw(self, screen, offset):
        screen_pos = self.get_rect().move(offset)
        pygame.draw.rect(screen, s.MAP_BORDER_COLOR, screen_pos, s.LINE_WIDTH)
