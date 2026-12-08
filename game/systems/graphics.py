# Drawing tools shared by several objects.

import math
import pygame
from game import config as c
from game.data.projectile_data import PROJECTILE_STYLES
from game.systems.shapes import SHAPES, Circle, Rectangle, shrink


# ============================================================
# Basic tools
# ============================================================

def soften(surface, amount, passes=1):
    # Blur: shrink by amount, enlarge again with smoothing. More passes make it softer and rounder.
    # A transparent surface should be filled in the drawn color with alpha 0 first (not transparent black),
    # otherwise the black mixes into the edges.
    width, height = surface.get_size()
    small = (max(1, width // amount), max(1, height // amount))
    for _ in range(passes):
        surface = pygame.transform.smoothscale(pygame.transform.smoothscale(surface, small), (width, height))
    return surface


def draw_filled(surface, shape, center, color):
    if isinstance(shape, Circle):
        pygame.draw.circle(surface, color, center, shape.radius)
    else:
        pygame.draw.polygon(surface, color, shape.get_points(center))


# ============================================================
# Projectile images
# ============================================================

# Image caches
# projectile_images: (shape name, shape values, style, tail) -> (body, gloss) at full size, pointing right.
# rotated_images: same key plus angle -> finished image (body turned to the angle, gloss on top).
projectile_images = {}
rotated_images = {}


def get_projectile_image(definition, scale=1, direction=None):
    # Image of a weapon's projectile (projectile_shape, projectile_shapes, projectile_style, projectile_tail),
    # rendered once, then reused by every projectile of that kind. With a tail it points in direction; the turned
    # images are cached in steps of PROJECTILE_ANGLE_STEP degrees. The gloss spot is added after turning, so the
    # light always comes from up left. scale < 1 shrinks the image (dissolving bullet, forming bullet).
    # The center of the image is always the center of the hitbox (for a tail: the circle in the tip).
    shape_name = definition["projectile_shape"]
    values = definition["projectile_shapes"][shape_name]
    tail = definition["projectile_tail"]
    key = (shape_name, tuple(sorted(values.items())), definition["projectile_style"], tail)
    if key not in projectile_images:
        projectile_images[key] = render_projectile(SHAPES[shape_name], values, PROJECTILE_STYLES[definition["projectile_style"]], tail)
    angle = 0
    if tail > 0 and direction is not None and direction.length() > 0:
        step = c.PROJECTILE_ANGLE_STEP
        angle = round(pygame.Vector2(1, 0).angle_to(direction) / step) * step % 360
    turned_key = key + (angle,)
    if turned_key not in rotated_images:
        body, gloss = projectile_images[key]
        image = pygame.transform.rotozoom(body, -angle, 1) if angle else body.copy()
        if gloss is not None:
            image.blit(gloss, gloss.get_rect(center=image.get_rect().center))
        rotated_images[turned_key] = image
    image = rotated_images[turned_key]
    if scale >= 1:
        return image
    width, height = image.get_size()
    return pygame.transform.smoothscale(image, (max(1, round(width * scale)), max(1, round(height * scale))))


def render_projectile(shape_class, values, style, tail=0):
    # Built from stacked shapes, larger by PROJECTILE_SUPERSAMPLING, then shrunk with smoothing:
    # 1. shadow: the body grown by PROJECTILE_SHADOW_WIDTH in black, blurred, so it fades outwards
    # 2. gradient: the body shrunk step by step (shrink), each step a bit closer to center_color
    # 3. gloss spot: a small white circle up left, blurred, returned separately (added after turning)
    # tail > 0 (only for circles): a cartridge bullet pointing right. The circle is the round tip and the hitbox,
    # behind it a body of tail radii with a flat end. The canvas reaches as far forward as backward,
    # so the tip's center stays in the middle of the image, also when the image is turned.
    factor = c.PROJECTILE_SUPERSAMPLING
    shape = shape_class(**{key: value * factor for key, value in values.items()})
    if tail > 0 and not isinstance(shape, Circle):
        raise ValueError("projectile_tail needs projectile_shape \"circle\"")
    tail_length = tail * shape.bounding_radius
    shadow_width = round(c.PROJECTILE_SHADOW_WIDTH * factor)
    size = math.ceil(2 * (shape.bounding_radius + tail_length + 2 * shadow_width))
    # Whole multiple, so shrinking does not distort
    size = math.ceil(size / factor) * factor
    center = pygame.Vector2(size / 2, size / 2)
    image = pygame.Surface((size, size), pygame.SRCALPHA)

    if style["shadow"] > 0:
        shadow = pygame.Surface((size, size), pygame.SRCALPHA)
        draw_body(shadow, shape, center, -shadow_width, tail_length, (0, 0, 0, round(255 * style["shadow"])))
        image.blit(soften(shadow, max(2, shadow_width // 2)), (0, 0))

    if isinstance(shape, Circle):
        inradius = shape.radius
    elif isinstance(shape, Rectangle):
        inradius = min(shape.width, shape.height) / 2
    else:
        inradius = shape.radius * math.cos(math.pi / shape.corner_count)
    steps = max(1, math.floor(inradius))
    for step in range(steps):
        # t: 0 at the edge, almost 1 in the center. Inside core (share of the radius) only center_color.
        t = step / steps
        share = min(t / (1 - style["core"]), 1)
        color = [round(edge + (middle - edge) * share) for edge, middle in zip(style["edge_color"], style["center_color"])]
        draw_body(image, shape, center, step, tail_length, color)

    gloss = None
    if style["highlight"] > 0:
        gloss = pygame.Surface((size, size), pygame.SRCALPHA)
        # Transparent white, not transparent black: blurring would darken the spot
        gloss.fill((255, 255, 255, 0))
        spot = center + pygame.Vector2(-0.35, -0.35) * inradius
        pygame.draw.circle(gloss, (255, 255, 255, round(255 * style["highlight"])), spot, inradius * 0.3)
        gloss = pygame.transform.smoothscale(soften(gloss, max(2, round(inradius * 0.3))), (size // factor, size // factor))

    return pygame.transform.smoothscale(image, (size // factor, size // factor)), gloss


def draw_body(surface, shape, center, inset, tail_length, color):
    # The shape moved inwards by inset (outwards if negative); with a tail also the body behind the tip:
    # a rectangle as wide as the shrunk circle, from the tip's center back to tail_length, its end moved in by inset.
    inner = shrink(shape, inset)
    draw_filled(surface, inner, center, color)
    length = tail_length - inset
    if tail_length > 0 and length > 0 and inner.radius > 0:
        pygame.draw.rect(surface, color, pygame.Rect(center.x - length, center.y - inner.radius, length, 2 * inner.radius))
