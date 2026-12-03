import pygame


# Base class for game objects
class RectangleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]
    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.width = width
        self.height = height


    def update(self, dt: float) -> None:
        # must override
        pass


    def draw(self, screen: pygame.Surface, offset: pygame.Vector2) -> None:
        # must override
        pass


    def get_rect(self) -> pygame.Rect:
        rect = pygame.Rect(0, 0, self.width, self.height)
        # Auf ganze Pixel runden statt von pygame.Rect abschneiden lassen (siehe CircleShape.screen_position)
        rect.center = (round(self.position.x), round(self.position.y))
        return rect


    def collides_with(self, other):
        # other ist ein Kreis (Spieler oder Projektil).
        # Kreismittelpunkt auf das Rechteck begrenzen: ergibt den Punkt im Rechteck, der dem Kreis am nächsten liegt.
        left = self.position.x - self.width / 2
        right = self.position.x + self.width / 2
        top = self.position.y - self.height / 2
        bottom = self.position.y + self.height / 2
        closest = pygame.Vector2(
            pygame.math.clamp(other.position.x, left, right),
            pygame.math.clamp(other.position.y, top, bottom),
        )
        return other.position.distance_to(closest) <= other.radius
