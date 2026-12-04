import pygame
from game import settings as s


class Camera:
    def __init__(self, x, y, bounds):
        self.position = pygame.Vector2(x, y)
        self.center = pygame.Vector2(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2)
        self.bounds = bounds


    def follow(self, target):
        self.position = target.position.copy()
        self.position.x = pygame.math.clamp(self.position.x, self.bounds.left + self.center.x - s.CAMERA_MARGIN, self.bounds.right - self.center.x + s.CAMERA_MARGIN)
        self.position.y = pygame.math.clamp(self.position.y, self.bounds.top + self.center.y - s.CAMERA_MARGIN, self.bounds.bottom - self.center.y + s.CAMERA_MARGIN)


    def offset(self):
        offset = self.center - self.position
        return pygame.Vector2(round(offset.x), round(offset.y))