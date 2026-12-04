import pygame
from game.systems.shapes import collide


class GameObject(pygame.sprite.Sprite):
    # Base class for everything that exists in the game world.
    # New instances add themselves to the groups in the class attribute containers.
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x, y, shape):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.shape = shape


    def update(self, dt):
        pass


    def draw(self, screen, offset):
        pass


    def screen_position(self, offset):
        # Round the world position to whole pixels, then shift it by the (integer) camera offset.
        # This puts every object on the same pixel grid each frame, so nothing jitters.
        return pygame.Vector2(round(self.position.x), round(self.position.y)) + offset


    def collides_with(self, other):
        return self.get_push(other) is not None


    def get_push(self, other):
        # Shortest vector that moves other out of self, None if they do not touch.
        return collide(self.shape, self.position, other.shape, other.position)
