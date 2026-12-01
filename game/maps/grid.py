import pygame
from game import settings as s
import random


class Grid:
    def __init__(self, bounds):
        self.bounds = bounds
        self.columns = self.bounds.width // s.CELL_SIZE
        self.rows = self.bounds.height // s.CELL_SIZE
        self.cells = self.generate()
        self.font = pygame.font.Font(s.GRID_FONT, s.GRID_FONT_SIZE)
        self.glyphs = {char: self.font.render(char, True, s.GRID_COLOR) for char in s.GRID_CHARS}


    def draw(self, screen, offset):
        for row in range(self.rows):
            for column in range(self.columns):
                char = self.cells[row][column]
                if char == " ":
                    continue
                x = self.bounds.left + column * s.CELL_SIZE + offset.x
                y = self.bounds.top + row * s.CELL_SIZE + offset.y
                screen.blit(self.glyphs[char], (x, y))


    def generate(self):
        rng = random.Random(s.GRID_SEED)
        cells = []
        for row in range(self.rows):
            line = []
            for column in range(self.columns):
                picked = rng.choices(s.GRID_CHARS, weights = s.GRID_WEIGHTS)[0]
                line.append(picked)
            cells.append(line)
        return cells