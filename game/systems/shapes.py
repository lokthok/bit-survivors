# Shapes without position. The owner passes its position on every call.
# Shapes never rotate. Every shape is convex: a circle or a polygon with fixed corners.
# collide() checks any shape against any shape and returns the push vector.

import math
import pygame


# ============================================================
# Shapes
# ============================================================

class Circle:
    def __init__(self, radius):
        self.radius = radius
        self.bounding_radius = radius


    def project(self, position, axis):
        center = position.dot(axis)
        return center - self.radius, center + self.radius


class ConvexPolygon:
    # corners: positions relative to the center
    def __init__(self, corners):
        self.corners = [pygame.Vector2(corner) for corner in corners]
        self.bounding_radius = max(corner.length() for corner in self.corners)
        self.axes = self.get_axes()


    def get_axes(self):
        # One normal per edge. Parallel edges share an axis, so it is stored only once.
        axes = []
        for i in range(len(self.corners)):
            edge = self.corners[(i + 1) % len(self.corners)] - self.corners[i]
            normal = pygame.Vector2(-edge.y, edge.x).normalize()
            if not any(abs(axis.cross(normal)) < 1e-9 for axis in axes):
                axes.append(normal)
        return axes


    def get_points(self, position):
        return [position + corner for corner in self.corners]


    def project(self, position, axis):
        values = [point.dot(axis) for point in self.get_points(position)]
        return min(values), max(values)


class Rectangle(ConvexPolygon):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        half_w = width / 2
        half_h = height / 2
        super().__init__([(-half_w, -half_h), (half_w, -half_h), (half_w, half_h), (-half_w, half_h)])


    def get_rect(self, position):
        rect = pygame.Rect(0, 0, self.width, self.height)
        rect.center = (round(position.x), round(position.y))
        return rect


class RegularPolygon(ConvexPolygon):
    # radius: distance from the center to the corners.
    # start_angle: angle of the first corner, measured from straight up. 0 means a corner points up.
    def __init__(self, radius, corner_count, start_angle=0):
        self.radius = radius
        self.corner_count = corner_count
        angle = 360 / corner_count
        super().__init__([pygame.Vector2(0, -radius).rotate(start_angle + angle * i) for i in range(corner_count)])


class Triangle(RegularPolygon):
    # A corner points up.
    def __init__(self, radius):
        super().__init__(radius, 3)


class Pentagon(RegularPolygon):
    # A corner points up.
    def __init__(self, radius):
        super().__init__(radius, 5)


class Hexagon(RegularPolygon):
    # Corners point left and right, top and bottom are flat.
    def __init__(self, radius):
        super().__init__(radius, 6, 30)


def shrink(shape, amount):
    # Same shape, every edge moved inwards by amount. Used to draw borders as two filled shapes.
    # Regular polygons: the corner radius shrinks by more than amount, because the edges lie
    # closer to the center than the corners (the distance to the edges is radius * cos(180° / corners)).
    if isinstance(shape, Circle):
        return Circle(shape.radius - amount)
    if isinstance(shape, Rectangle):
        return Rectangle(shape.width - 2 * amount, shape.height - 2 * amount)
    return type(shape)(shape.radius - amount / math.cos(math.pi / shape.corner_count))


SHAPES = {
    "circle": Circle,
    "rectangle": Rectangle,
    "triangle": Triangle,
    "pentagon": Pentagon,
    "hexagon": Hexagon,
}


# ============================================================
# Collision
# ============================================================

def collide(shape_a, position_a, shape_b, position_b):
    # Returns None if the shapes do not touch.
    # Otherwise returns the shortest vector that moves b out of a (zero length when they only touch).
    difference = position_b - position_a

    # Broad phase: bounding circles
    reach = shape_a.bounding_radius + shape_b.bounding_radius
    if difference.length_squared() > reach ** 2:
        return None

    if isinstance(shape_a, Circle) and isinstance(shape_b, Circle):
        return collide_circles(shape_a, shape_b, difference)

    return collide_sat(shape_a, position_a, shape_b, position_b)


def collide_circles(circle_a, circle_b, difference):
    distance = difference.length()
    overlap = circle_a.radius + circle_b.radius - distance
    if overlap < 0:
        return None
    if distance == 0:
        return pygame.Vector2(overlap, 0)
    return difference / distance * overlap


def collide_sat(shape_a, position_a, shape_b, position_b):
    # Separating Axis Theorem: the shapes do not overlap if their projections are apart on any axis.
    axes = get_axes(shape_a, position_a, shape_b, position_b)

    smallest_overlap = None
    push = None
    for axis in axes:
        min_a, max_a = shape_a.project(position_a, axis)
        min_b, max_b = shape_b.project(position_b, axis)

        # push_forward moves b along the axis, push_backward against it.
        push_forward = max_a - min_b
        push_backward = max_b - min_a
        if push_forward < 0 or push_backward < 0:
            return None

        if push_forward <= push_backward:
            overlap, direction = push_forward, axis
        else:
            overlap, direction = push_backward, -axis

        if smallest_overlap is None or overlap < smallest_overlap:
            smallest_overlap = overlap
            push = direction * overlap

    return push


def get_axes(shape_a, position_a, shape_b, position_b):
    axes = []
    for shape in (shape_a, shape_b):
        if isinstance(shape, ConvexPolygon):
            axes.extend(shape.axes)

    # A circle against a polygon also needs the axis from the circle center to the closest corner.
    for circle, circle_position, polygon, polygon_position in (
        (shape_a, position_a, shape_b, position_b),
        (shape_b, position_b, shape_a, position_a),
    ):
        if isinstance(circle, Circle) and isinstance(polygon, ConvexPolygon):
            closest = min(polygon.get_points(polygon_position), key=lambda point: point.distance_squared_to(circle_position))
            axis = closest - circle_position
            if axis.length_squared() > 0:
                axes.append(axis.normalize())

    return axes
