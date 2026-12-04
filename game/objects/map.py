import pygame
from game import settings as s
from game.objects.game_object import GameObject
from game.systems.shapes import Rectangle


class Map(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2     center in world coordinates
    # - self.shape               Rectangle   playing field without position
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        super().__init__(x, y, Rectangle(width, height))


    def draw(self, screen, offset):
        screen_pos = self.get_rect().move(offset)
        pygame.draw.rect(screen, s.MAP_BORDER_COLOR, screen_pos, s.LINE_WIDTH)


    def get_rect(self):
        return self.shape.get_rect(self.position)
