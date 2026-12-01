import pygame
from game import settings as s


class Camera:
    def __init__(self, x, y):
        self.position = pygame.Vector2(x, y)
        self.center = pygame.Vector2(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2)


    def follow(self, target):
        self.position = target.position.copy()


    def offset(self):
        return self.center - self.position