import pygame


# Base class for game objects
class RectangleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, width: float, height: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = (x, y)

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass
    
    def collides_with(self, other):
        # wip
        pass