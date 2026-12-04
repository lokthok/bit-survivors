import pygame


class Enemy(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]
    def __init__(self, x, y, shape, health):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.shape = shape
        self.health = health


    def collides_with(self, other):
        return self.shape.collides_with(self.position, other)


    def take_damage(self, amount, source):
        self.health -= amount
        if self.health <= 0:
            self.die()


    def die(self):
        self.kill()