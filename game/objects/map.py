import pygame
from game import settings as s
from game.systems.shapes import Rectangle


class Map(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.shape = Rectangle(width, height)


    def draw(self, screen, offset):
        screen_pos = self.get_rect().move(offset)
        pygame.draw.rect(screen, s.MAP_BORDER_COLOR, screen_pos, s.LINE_WIDTH)


    def get_rect(self):
        return self.shape.get_rect(self.position)
