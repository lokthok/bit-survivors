import pygame
from game import config as c
from game.objects.game_object import GameObject
from game.systems.shapes import Rectangle


class Map(GameObject):
    # Playing field, built from its complete definition (entry in MAP_DEFINITIONS on top of MAP_DEFAULTS).
    # Inherited from GameObject:
    # - self.position            Vector2     center in world coordinates
    # - self.shape               Rectangle   playing field without position
    def __init__(self, x: float, y: float, definition) -> None:
        super().__init__(x, y, Rectangle(definition["width"], definition["height"]))
        self.definition = definition
        self.border_color = definition["border_color"]
        self.line_width = c.LINE_WIDTH


    def draw(self, screen, offset):
        screen_pos = self.get_rect().move(offset)
        pygame.draw.rect(screen, self.border_color, screen_pos, self.line_width)


    def get_rect(self):
        return self.shape.get_rect(self.position)


    def cell_center(self, cell):
        # Pixel position of the middle of a cell (column, row), counted from the top left corner of the map.
        column, row = cell
        x = self.get_rect().left + column * c.CELL_SIZE + c.CELL_SIZE / 2
        y = self.get_rect().top + row * c.CELL_SIZE + c.CELL_SIZE / 2
        return (x, y)