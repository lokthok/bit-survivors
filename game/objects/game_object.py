import pygame
from game.systems.shapes import collide, Circle


class GameObject(pygame.sprite.Sprite):
    # Base class for everything that exists in the game world.
    # New instances add themselves to the groups in the class attribute containers
    # and always to all_objects, the group of every game object.
    containers: tuple[pygame.sprite.Group, ...]
    all_objects = pygame.sprite.Group()

    def __init__(self, x, y, shape):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        self.add(GameObject.all_objects)

        self.position = pygame.Vector2(x, y)
        self.shape = shape
        # flying: layer, flying or grounded, never both.
        # velocity: movement in the last frame in px/s, set by objects that move.
        self.flying = False
        self.velocity = pygame.Vector2(0, 0)


    def update(self, dt):
        pass


    def draw(self, screen, offset):
        pass


    def draw_shape(self, screen, offset, color, width=0):
        # Draws the shape at the rounded position. width 0 fills it, otherwise only the outline.
        center = self.screen_position(offset)
        if isinstance(self.shape, Circle):
            pygame.draw.circle(screen, color, center, self.shape.radius, width)
        else:
            pygame.draw.polygon(screen, color, self.shape.get_points(center), width)


    def screen_position(self, offset):
        # Round the world position to whole pixels, then shift it by the (integer) camera offset.
        # This puts every object on the same pixel grid each frame, so nothing jitters.
        return pygame.Vector2(round(self.position.x), round(self.position.y)) + offset


    def collides_with(self, other):
        return self.get_push(other) is not None


    def get_push(self, other):
        # Shortest vector that moves other out of self, None if they do not touch.
        return collide(self.shape, self.position, other.shape, other.position)
