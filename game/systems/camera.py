import pygame
from game import config as c


class Camera:
    def __init__(self, bounds):
        self.position = pygame.Vector2(0, 0)
        self.center = pygame.Vector2(c.SCREEN_WIDTH / 2, c.SCREEN_HEIGHT / 2)
        self.bounds = bounds
        self.margin = c.CAMERA_MARGIN


    def follow(self, target):
        # The drawn (interpolated) position, so the camera moves as smoothly as the target is drawn
        self.position = target.drawn_position()
        # Map narrower or lower than the window (plus margin on both sides): nothing to follow, the camera stays in its middle
        if self.bounds.width + 2 * self.margin < 2 * self.center.x:
            self.position.x = self.bounds.centerx
        else:
            self.position.x = pygame.math.clamp(self.position.x, self.bounds.left + self.center.x - self.margin, self.bounds.right - self.center.x + self.margin)
        if self.bounds.height + 2 * self.margin < 2 * self.center.y:
            self.position.y = self.bounds.centery
        else:
            self.position.y = pygame.math.clamp(self.position.y, self.bounds.top + self.center.y - self.margin, self.bounds.bottom - self.center.y + self.margin)


    def offset(self):
        offset = self.center - self.position
        return pygame.Vector2(round(offset.x), round(offset.y))
