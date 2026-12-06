from game import config as c
from game.data.enemies import ENEMY_DEFINITIONS
from game.objects.game_object import GameObject
from game.objects.weapon import Weapon
from game.systems.ai import AI_TYPES
from game.systems.shapes import SHAPES


class Enemy(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               shape     hitbox without position, built from the entry
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    True if the shapes touch
    # - get_push(other)          method    shortest vector that moves other out of self
    _layer = 1
    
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


    def update(self, dt):
        self.ai.update(dt)
        for weapon in self.weapons:
            weapon.update(dt)


    def draw(self, screen, offset):
        for weapon in self.weapons:
            weapon.draw(screen, offset)
        self.draw_shape(screen, offset, self.color)
        self.draw_shape(screen, offset, self.border_color, self.line_width)


    def take_damage(self, amount, source):
        self.health -= amount
        if self.health <= 0:
            self.die()


    def die(self):
        self.kill()
