import pygame
from game.systems.shapes import collide, Circle


class GameObject(pygame.sprite.Sprite):
    # Base class for everything that exists in the game world.
    # New instances add themselves to the groups in the class attribute containers
    # and always to all_objects, the group of every game object.
    containers: tuple[pygame.sprite.Group, ...]
    all_objects = pygame.sprite.Group()
    # interpolation: how far drawing is between the position before and after the last logic step (0 to 1),
    # set by the game loop every frame. Only for drawing, the logic never uses it.
    interpolation = 1.0

    def __init__(self, x, y, shape):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        self.add(GameObject.all_objects)

        self.position = pygame.Vector2(x, y)
        # previous_position: position before the current logic step, set by the game loop before every step
        self.previous_position = self.position.copy()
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


    def drawn_position(self):
        # Where the object is drawn: between previous_position and position, by interpolation.
        # Keeps movement smooth at any frame rate, even if a frame holds zero, one or two logic steps.
        return self.previous_position.lerp(self.position, GameObject.interpolation)


    def screen_position(self, offset):
        # Round the drawn position to whole pixels, then shift it by the (integer) camera offset.
        # This puts every object on the same pixel grid each frame, so nothing jitters.
        position = self.drawn_position()
        return pygame.Vector2(round(position.x), round(position.y)) + offset


    def collides_with(self, other):
        return self.get_push(other) is not None


    def get_push(self, other):
        # Shortest vector that moves other out of self, None if they do not touch.
        return collide(self.shape, self.position, other.shape, other.position)
