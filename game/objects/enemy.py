import math
import pygame
from game import config as c
from game.data.enemies import ENEMY_DEFINITIONS
from game.objects.game_object import GameObject
from game.objects.weapon import Weapon
from game.systems.ai import AI_TYPES
from game.systems.effects import EFFECTS
from game.systems.shapes import SHAPES, Circle


class Enemy(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               shape     hitbox without position, built from the entry
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    True if the shapes touch
    # - get_push(other)          method    shortest vector that moves other out of self
    _layer = 1
    images = {}    # one prerendered image per enemy type, key: name

    def __init__(self, x, y, name, target):
        definition = ENEMY_DEFINITIONS[name]
        shape_name = definition["shape"]
        shape = SHAPES[shape_name](**definition["shapes"][shape_name])
        super().__init__(x, y, shape)

        self.name = name
        self.definition = definition
        self.target = target
        self.max_health = definition["max_health"]
        self.health = self.max_health
        self.speed = definition["speed"]
        self.color = definition["color"]
        self.border_color = definition["border_color"]
        self.flying = definition["flying"]
        self.tags = set(definition["tags"])
        self.target_tags = set(definition["target_tags"])
        self.immunities = set(definition["immunities"])
        self.line_width = c.LINE_WIDTH
        self.ai = AI_TYPES[definition["ai_type"]](self)
        self.weapons = [Weapon(weapon_name, self) for weapon_name in definition["weapons"]]
        self.on_death = list(definition["on_death"])


    def update(self, dt):
        self.ai.update(dt)
        for weapon in self.weapons:
            weapon.update(dt)


    def draw(self, screen, offset):
        image = self.get_image()
        screen.blit(image, image.get_rect(center=self.screen_position(offset)))


    def get_image(self):
        # Rendered once per enemy type, then reused by every enemy of that type.
        if self.name not in Enemy.images:
            Enemy.images[self.name] = self.render_image()
        return Enemy.images[self.name]


    def render_image(self):
        # pixel: draw smaller, enlarge without smoothing, every drawn pixel becomes a visible block.
        # smooth: draw larger, shrink with smoothing, like the player.
        pixel = c.ENEMY_RENDER_MODE == "pixel"
        factor = 1 / c.ENEMY_PIXEL_SIZE if pixel else c.ENEMY_SUPERSAMPLING
        shape_name = self.definition["shape"]
        values = self.definition["shapes"][shape_name]
        shape = SHAPES[shape_name](**{key: value * factor for key, value in values.items()})
        line_width = max(1, round(self.line_width * factor))

        size = math.ceil(2 * (shape.bounding_radius + line_width)) + 2
        if not pixel:
            size = math.ceil(size / factor) * factor    # whole multiple, so shrinking does not distort
        center = pygame.Vector2(size / 2, size / 2)
        layer = pygame.Surface((size, size), pygame.SRCALPHA)
        for color, width in ((self.color, 0), (self.border_color, line_width)):
            if isinstance(shape, Circle):
                pygame.draw.circle(layer, color, center, shape.radius, width)
            else:
                pygame.draw.polygon(layer, color, shape.get_points(center), width)

        if pixel:
            return pygame.transform.scale(layer, (size * c.ENEMY_PIXEL_SIZE, size * c.ENEMY_PIXEL_SIZE))
        return pygame.transform.smoothscale(layer, (size // factor, size // factor))


    def take_damage(self, amount, source):
        self.health -= amount
        if self.health <= 0:
            self.die()


    def die(self):
        # Runs the effects from on_death, then leaves the game.
        for effect in self.on_death:
            EFFECTS[effect["effect"]](self, effect)
        self.kill()
