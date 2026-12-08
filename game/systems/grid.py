import pygame
import random
import math
from game import config as c


class Grid:
    # Background grid of characters. Its values come from the map entry in MAP_DEFINITIONS.
    def __init__(self, bounds, definition):
        self.bounds = bounds
        self.cell_size = c.CELL_SIZE
        self.screen_width = c.SCREEN_WIDTH
        self.screen_height = c.SCREEN_HEIGHT
        self.chars = definition["grid_chars"]
        self.weights = definition["grid_weights"]
        self.seed = definition["grid_seed"]
        self.columns = self.bounds.width // self.cell_size
        self.rows = self.bounds.height // self.cell_size
        self.cells = self.generate()
        self.font = pygame.font.Font(c.GRID_FONT, definition["grid_font_size"])
        self.glyphs = {char: self.font.render(char, True, definition["grid_color"]) for char in self.chars}


    def draw(self, screen, offset):
        # Only the cells that are on screen
        first_column, last_column = self.visible_range(-offset.x - self.bounds.left, self.screen_width, self.columns)
        first_row, last_row = self.visible_range(-offset.y - self.bounds.top, self.screen_height, self.rows)

        for row in range(first_row, last_row):
            for column in range(first_column, last_column):
                char = self.cells[row][column]
                if char == " ":
                    continue
                x = self.bounds.left + column * self.cell_size + offset.x
                y = self.bounds.top + row * self.cell_size + offset.y
                glyph = self.glyphs[char]
                center = (x + self.cell_size / 2, y + self.cell_size / 2)
                screen.blit(glyph, glyph.get_rect(center=center))


    def visible_range(self, start, length, count):
        # start: left or top screen edge in grid coordinates, length: screen size in pixels
        first = max(0, math.floor(start / self.cell_size))
        last = min(count, math.ceil((start + length) / self.cell_size))
        return first, last


    def generate(self):
        rng = random.Random(self.seed)
        cells = []
        for row in range(self.rows):
            line = []
            for column in range(self.columns):
                picked = rng.choices(self.chars, weights=self.weights)[0]
                line.append(picked)
            cells.append(line)
        return cells
