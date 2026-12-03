import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]
    def __init__(self, x: float, y: float, radius: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius


    def update(self, dt: float) -> None:
        # must override
        pass


    def draw(self, screen: pygame.Surface, offset: pygame.Vector2) -> None:
        # must override
        pass


    def screen_position(self, offset: pygame.Vector2) -> pygame.Vector2:
        # Weltposition auf ganze Pixel runden, dann um den (ganzzahligen) Kamera-Offset verschieben.
        # So landen alle Objekte jedes Bild auf demselben Pixelraster und zittern nicht.
        return pygame.Vector2(round(self.position.x), round(self.position.y)) + offset


    def collides_with(self, other):
        distance = pygame.math.Vector2.distance_to(self.position, other.position)
        return distance <= self.radius + other.radius
