import pygame


class Haze(pygame.sprite.Sprite):
    # Visual effect without hitbox: one soft, blurred puff that slowly grows and fades out. Not a GameObject.
    # A trail is a row of puffs left behind by a moving object (Bullet.leave_trail()).
    # The soft image is rendered once per preset (images), then every frame only enlarged, dimmed and
    # added onto the screen (BLEND_ADD: only brightens what lies below, black stays invisible).
    containers: tuple[pygame.sprite.Group, ...]
    _layer = 0    # below enemies and player, like the projectiles
    images = {}    # preset key -> soft puff image

    def __init__(self, position, values, color):
        super().__init__(*self.containers)
        self.position = pygame.Vector2(position)
        self.lifetime = values["lifetime"]
        self.grow = values["grow"]
        self.intensity = values["intensity"]
        self.age = 0
        self.image = self.get_image(values, color)


    @classmethod
    def get_image(cls, values, color):
        # A small square in the middle of a black surface, blurred twice with smoothscale (small, then large again).
        # color comes from the source (e.g. the bullet's color), so one preset fits every bullet.
        key = (values["size"], color, values["blur"])
        if key not in cls.images:
            blur = values["blur"]
            size = values["size"]
            padding = blur * 2
            side = size + 2 * padding
            image = pygame.Surface((side, side))
            image.fill(color, pygame.Rect(padding, padding, size, size))
            small = max(1, side // blur)
            for _ in range(2):
                image = pygame.transform.smoothscale(pygame.transform.smoothscale(image, (small, small)), (side, side))
            cls.images[key] = image
        return cls.images[key]


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()


    def draw(self, screen, offset):
        progress = self.age / self.lifetime
        scale = 1 + self.grow * progress                               # grow < 0: shrinks while it fades
        brightness = round(255 * self.intensity * (1 - progress))      # fades out
        side = max(1, round(self.image.get_width() * scale))
        image = pygame.transform.smoothscale(self.image, (side, side))
        image.fill((brightness, brightness, brightness), special_flags=pygame.BLEND_MULT)
        center = pygame.Vector2(round(self.position.x), round(self.position.y)) + offset
        screen.blit(image, image.get_rect(center=center), special_flags=pygame.BLEND_ADD)
