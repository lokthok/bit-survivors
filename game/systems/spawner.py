import pygame
import random
from game import settings as s


class Spawner(pygame.sprite.Sprite):
    containers: pygame.sprite.Group
    

    def __init__(self, enemy_class, target, interval) -> None:
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.enemy_class = enemy_class
        self.target = target
        self.interval = interval
        self.spawn_timer = 0.0


    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer < self.interval:
            return
        self.spawn_timer = 0
        angle = random.uniform(0, 360)
        offset = pygame.Vector2(s.SPAWN_DISTANCE, 0).rotate(angle)
        position = self.target.position + offset
        self.enemy_class(position.x, position.y, self.target)
