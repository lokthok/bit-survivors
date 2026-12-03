import pygame


def closest_point_on_segment(point, a, b):
    edge = b - a
    t = (point - a).dot(edge) / edge.length_squared()
    t = pygame.math.clamp(t, 0, 1)
    return a + edge * t

class Circle:
    def __init__ (self, radius):
        self.radius = radius

    
    def collides_with(self, position, other):
        distance = pygame.math.Vector2.distance_to(position, other.position)
        return distance <= self.radius + other.radius

    
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height


    def get_rect(self, position):
        rect = pygame.Rect(0, 0, self.width, self.height)
        rect.center = (round(position.x), round(position.y))
        return rect


    def collides_with(self, position, other):
        left = position.x - self.width / 2
        right = position.x + self.width / 2
        top = position.y - self.height / 2
        bottom = position.y + self.height / 2

        closest = pygame.Vector2(
            pygame.math.clamp(other.position.x, left, right),
            pygame.math.clamp(other.position.y, top, bottom),
        )

        return other.position.distance_to(closest) <= other.radius


class Hexagon():
    def __init__(self, radius):
        self.radius = radius
        self.corners = [pygame.Vector2(0, -radius).rotate(60 * i) for i in range(6)]
        
        
    def collides_with(self, position, other):
        points = [position + corner for corner in self.corners]
        inside = True

        for i in range(6):
            a = points[i]
            b = points[(i + 1) % 6]

            if (b - a).cross(other.position - a) < 0:
                inside = False

            closest = closest_point_on_segment(other.position, a, b)
            if other.position.distance_to(closest) <= other.radius:
                return True

        return inside
