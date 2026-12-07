import math
import pygame
from game.data.projectiles import PROJECTILE_STYLES


class Blast(pygame.sprite.Sprite):
    # Visual effect without hitbox: a soft cone from the weapon's muzzle towards its projectile, like a pressure wave.
    # Not a GameObject. Muzzle and direction come from the weapon every frame, so the cone stays at the owner
    # and keeps pointing at the projectile (a homing bullet leaves the line to the target). Once the projectile
    # is gone (hit), the cone keeps pointing at its last position.
    # The soft image is rendered once per preset (images), then every frame only stretched, rotated, dimmed
    # and added onto the screen (BLEND_ADD: only brightens what lies below, black stays invisible).
    containers: tuple[pygame.sprite.Group, ...]
    _layer = 0    # below enemies and player: the part inside the owner is covered by it
    images = {}    # preset key -> soft cone image, pointing right

    def __init__(self, weapon, target, values):
        super().__init__(*self.containers)
        self.weapon = weapon
        self.point = pygame.Vector2(target.position)    # where the cone points, until follow() names the projectile
        self.projectile = None
        # Sizes grow with the projectile: values are meant for a projectile of reference_radius.
        factor = weapon.projectile_radius / values["reference_radius"]
        values = dict(values, **{key: round(values[key] * factor) for key in ("length", "inset", "width")})
        self.length = values["length"]
        self.inset = values["inset"]
        self.width = values["width"]
        self.lifetime = values["lifetime"]
        self.grow_from = values["grow_from"]
        self.intensity = values["intensity"]
        self.wobble = values["wobble"]
        self.wobble_speed = values["wobble_speed"]
        self.age = 0
        self.image = self.get_image(values, PROJECTILE_STYLES[weapon.definition["projectile_style"]]["effect_color"])


    @classmethod
    def get_image(cls, values, color):
        # Cone pointing right, base on the left, tip on the right, soft edges.
        # Drawn sharp, then shrunk and enlarged again with smoothscale: that blurs the edges.
        # The long sides bend inwards: the half width shrinks with (1 - t) ** curve along the cone (t: 0 base, 1 tip).
        # color comes from the weapon's projectile style (effect_color), so enemy and player blasts differ.
        key = (values["length"], values["inset"], values["width"], values["curve"], color, values["blur"])
        if key not in cls.images:
            blur = values["blur"]
            padding = blur * 2
            total = values["inset"] + values["length"]
            size = (total + 2 * padding, values["width"] + 2 * padding)
            image = pygame.Surface(size)
            middle = size[1] / 2
            steps = 16
            upper = []
            for step in range(steps + 1):
                t = step / steps
                half_width = values["width"] / 2 * (1 - t) ** values["curve"]
                upper.append((padding + t * total, middle - half_width))
            lower = [(x, 2 * middle - y) for x, y in reversed(upper)]
            pygame.draw.polygon(image, color, upper + lower)
            small = (max(1, size[0] // blur), max(1, size[1] // blur))
            image = pygame.transform.smoothscale(pygame.transform.smoothscale(image, small), size)
            cls.images[key] = image
        return cls.images[key]


    def follow(self, projectile):
        # From now on the cone points at this projectile.
        self.projectile = projectile


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()


    def draw(self, screen, offset):
        progress = self.age / self.lifetime
        grow = self.grow_from + (1 - self.grow_from) * (1 - (1 - progress) ** 2)    # fast at first, then slower
        thickness = 1 + self.wobble * math.sin(self.age * self.wobble_speed)       # slight wavering of the width
        brightness = round(255 * self.intensity * (1 - progress))                  # fades out

        width, height = self.image.get_size()
        image = pygame.transform.smoothscale(self.image, (max(1, round(width * grow)), max(1, round(height * thickness))))
        if self.projectile is not None and self.projectile.alive():
            self.point = pygame.Vector2(self.projectile.position)
        position, direction = self.weapon.muzzle_towards(self.point)
        image = pygame.transform.rotate(image, -pygame.Vector2(1, 0).angle_to(direction))
        image.fill((brightness, brightness, brightness), special_flags=pygame.BLEND_MULT)

        # The base sits inset pixels behind the muzzle; the image center is halfway along the grown cone.
        base = position - self.inset * grow * direction
        center = base + direction * ((self.inset + self.length) * grow / 2)
        center = pygame.Vector2(round(center.x), round(center.y)) + offset
        screen.blit(image, image.get_rect(center=center), special_flags=pygame.BLEND_ADD)
