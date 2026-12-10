import math
import pygame
from game import config as c
from game.data.enemy_data import ENEMY_DEFINITIONS, ENEMY_DEFAULTS
from game.objects.game_object import GameObject
from game.objects.weapon import Weapon
from game.systems.ai import AI_TYPES
from game.systems.effects import EFFECTS
from game.systems.shapes import SHAPES, Circle, shrink
from game.systems.definitions import with_defaults
from game.systems.events import add_event


class Enemy(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               shape     hitbox without position, built from the entry
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    True if the shapes touch
    # - get_push(other)          method    shortest vector that moves other out of self
    #
    # images, flash_images: one prerendered normal and hit flash image per look, key: image_key
    # (shape, shape values and colors), so enemies that look alike share one image.
    _layer = 1
    images = {}
    flash_images = {}

    def __init__(self, x, y, name, target, changed=None):
        # The complete definition (defaults, then the entry, then changed on top), see ENEMY_DEFAULTS.
        # changed: values that differ only for this one enemy, e.g. from place_enemies of a map.
        entry = {**ENEMY_DEFINITIONS[name], **(changed or {})}
        definition = with_defaults("enemy", name, entry, ENEMY_DEFAULTS)
        shape_name = definition["shape"]
        shape = SHAPES[shape_name](**definition["shapes"][shape_name])
        super().__init__(x, y, shape)

        self.name = name
        self.definition = definition
        self.target = target
        self.max_health = definition["max_health"]
        self.health = self.max_health
        self.immortal = definition["immortal"]
        self.speed = definition["speed"]
        self.color = definition["color"]
        self.border_color = definition["border_color"]
        values = definition["shapes"][shape_name]
        self.image_key = (shape_name, tuple(sorted(values.items())), self.color, self.border_color)
        self.flying = definition["flying"]
        self.tags = set(definition["tags"])
        self.target_tags = set(definition["target_tags"])
        self.immunities = set(definition["immunities"])
        self.line_width = c.ENEMY_LINE_WIDTH
        self.ai = AI_TYPES[definition["ai_type"]](self)
        self.weapons = [Weapon(weapon_name, self) for weapon_name in definition["weapons"]]
        self.on_death = list(definition["on_death"])
        # Seconds since the last hit while the hit flash runs, otherwise None
        self.hit_time = None
        add_event("spawned", {
            "target": self,
            "health": self.health,
        })


    def update(self, dt):
        if self.hit_time is not None:
            self.hit_time += dt
            if self.hit_time >= c.HIT_FLASH_DURATION:
                self.hit_time = None
        start = self.position.copy()
        self.ai.update(dt)
        self.velocity = (self.position - start) / dt if dt > 0 else pygame.Vector2(0, 0)
        for weapon in self.weapons:
            weapon.update(dt)


    def draw(self, screen, offset):
        # While the hit flash runs, the flash image replaces the normal one.
        image = self.get_image() if self.hit_time is None else self.get_flash_image()
        screen.blit(image, image.get_rect(center=self.screen_position(offset)))


    def get_flash_image(self):
        # The enemy's shape in its hit flash colors (HIT_FLASH_MODE), rendered once per enemy type.
        if self.image_key not in Enemy.flash_images:
            if c.HIT_FLASH_MODE == "invert":
                core = tuple(255 - channel for channel in self.color)
                border = tuple(255 - channel for channel in self.border_color)
            elif c.HIT_FLASH_MODE == "swap":
                core, border = self.border_color, self.color
            else:
                core = c.HIT_FLASH_CORE_COLOR
                border = c.HIT_FLASH_BORDER_COLOR
            Enemy.flash_images[self.image_key] = self.render_image(core, border)
        return Enemy.flash_images[self.image_key]


    def get_image(self):
        # Rendered once per enemy type, then reused by every enemy of that type.
        if self.image_key not in Enemy.images:
            Enemy.images[self.image_key] = self.render_image(self.color, self.border_color)
        return Enemy.images[self.image_key]


    def render_image(self, fill_color, border_color):
        # pixel: draw smaller, enlarge without smoothing, every drawn pixel becomes a visible block.
        # smooth: draw larger, shrink with smoothing, like the player.
        # Border as two filled shapes, like the player: the full shape in border_color, on top the shape
        # shrunk by the border width in fill_color.
        pixel = c.ENEMY_RENDER_MODE == "pixel"
        factor = 1 / c.ENEMY_PIXEL_SIZE if pixel else c.ENEMY_SUPERSAMPLING
        shape_name = self.definition["shape"]
        values = self.definition["shapes"][shape_name]
        shape = SHAPES[shape_name](**{key: value * factor for key, value in values.items()})
        line_width = max(1, round(self.line_width * factor))

        size = math.ceil(2 * (shape.bounding_radius + line_width)) + 2
        if not pixel:
            # Whole multiple, so shrinking does not distort
            size = math.ceil(size / factor) * factor
        center = pygame.Vector2(size / 2, size / 2)
        layer = pygame.Surface((size, size), pygame.SRCALPHA)
        layers = [(shape, border_color), (shrink(shape, line_width), fill_color)]
        for layer_shape, color in layers:
            if isinstance(layer_shape, Circle):
                pygame.draw.circle(layer, color, center, layer_shape.radius)
            else:
                pygame.draw.polygon(layer, color, layer_shape.get_points(center))

        if pixel:
            return pygame.transform.scale(layer, (size * c.ENEMY_PIXEL_SIZE, size * c.ENEMY_PIXEL_SIZE))
        return pygame.transform.smoothscale(layer, (size // factor, size // factor))


    def take_damage(self, amount, source):
        # Start the hit flash, or restart it if it is still running
        self.hit_time = 0
        self.health -= amount
        add_event("hit", {
            "target": self,
            "amount": amount,
            "source": source,
            "health": self.health,
        })
        if self.health <= 0:
            if self.immortal:
                self.health = self.max_health
                add_event("refilled", {
                    "target": self,
                    "health": self.health,
                    "reason": "immortal",
                })
            else:
                self.die()


    def die(self):
        # Runs the effects from on_death, then leaves the game.
        add_event("died", {
            "target": self,
        })
        for effect in self.on_death:
            EFFECTS[effect["effect"]](self, effect)
        self.kill()
