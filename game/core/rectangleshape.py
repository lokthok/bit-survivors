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


    def get_rect(self) -> pygame.Rect:
        rect = pygame.Rect(0, 0, self.width, self.height)
        # Auf ganze Pixel runden statt von pygame.Rect abschneiden lassen (siehe CircleShape.screen_position)
        rect.center = (round(self.position.x), round(self.position.y))
        return rect


    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass


    def update(self, dt: float) -> None:
        # must override
        pass


    def collides_with(self, other):
        # wip
        pass