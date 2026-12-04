import pygame
from game import config as c
from game.data.enemies import ENEMY_DEFINITIONS
from game.objects.game_object import GameObject
from game.systems.shapes import SHAPES, Circle


class Enemy(GameObject):
    # Inherited from GameObject:
    # - self.position            Vector2   center in world coordinates
    # - self.shape               shape     hitbox without position, built from the entry
    # - screen_position(offset)  method    position rounded to whole pixels plus camera offset
    # - collides_with(other)     method    True if the shapes touch
    # - get_push(other)          method    shortest vector that moves other out of self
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
        self.tags = set(definition["tags"])
        self.target_tags = set(definition["target_tags"])
        self.immunities = set(definition["immunities"])
        self.line_width = c.LINE_WIDTH


    def draw(self, screen, offset):
        center = self.screen_position(offset)
        if isinstance(self.shape, Circle):
            pygame.draw.circle(screen, self.color, center, self.shape.radius)
            pygame.draw.circle(screen, self.border_color, center, self.shape.radius, self.line_width)
            return
        points = self.shape.get_points(center)
        pygame.draw.polygon(screen, self.color, points)
        pygame.draw.polygon(screen, self.border_color, points, self.line_width)


    def take_damage(self, amount, source):
        self.health -= amount
        if self.health <= 0:
            self.die()


    def die(self):
        self.kill()
