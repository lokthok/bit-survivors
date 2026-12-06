import pygame
from game.objects.game_object import GameObject
from game.systems.shapes import SHAPES


class Projectile(GameObject):
    # Attack object created by a weapon. Values come from the weapon's entry (projectile_*).
    # Inherited from GameObject:
    # - self.position, self.shape, draw_shape(), screen_position(), collides_with(), get_push()
    def __init__(self, weapon, target):
        definition = weapon.definition
        self.shape_class = SHAPES[definition["projectile_shape"]]
        self.shape_values = definition["projectile_shapes"][definition["projectile_shape"]]
        owner = weapon.owner
        super().__init__(owner.position.x, owner.position.y, self.shape_class(**self.shape_values))

        self.weapon = weapon
        self.owner = owner
        self.target = target
        self.damage = weapon.damage
        self.tags = set(weapon.tags)
        self.target_tags = set(owner.target_tags)
        self.reach = set(weapon.reach)
        self.color = definition["projectile_color"]
        self.hit_targets = set()


    def on_hit(self, target):
        # Called by the hit check. Every target is hit at most once.
        if target in self.hit_targets:
            return
        self.hit_targets.add(target)
        target.take_damage(self.damage, self)


class Bullet(Projectile):
    # Flies in its direction and turns towards its target by at most turn_rate degrees per second,
    # as long as it is homing. Disappears on the first hit or after its lifetime.
    def __init__(self, weapon, target):
        super().__init__(weapon, target)
        self.speed = weapon.definition["projectile_speed"]
        self.turn_rate = weapon.definition["projectile_turn_rate"]
        self.lifetime = weapon.definition["projectile_lifetime"]
        self.homing_time = weapon.definition["projectile_homing_time"]
        self.homing = True    # steers towards the target; once False, it stays False
        self.age = 0
        direction = (target.position - self.position)
        if direction.length() == 0:
            self.direction = pygame.Vector2(0,-1)
        else:
            self.direction = direction.normalize()


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()
            return
        step = self.speed * dt
        self.position += self.direction * step
        if self.homing_time is not None and self.age >= self.homing_time:
            self.homing = False
        if self.homing and self.target.alive():
            to_target = self.target.position - self.position
            angle = self.direction.angle_to(to_target)
            if angle >= 180:
                angle -= 360
            if angle <= -180:
                angle += 360
            max_turn = self.turn_rate * dt
            angle = min(angle, max_turn)
            angle = max(angle, -max_turn)
            self.direction.rotate_ip(angle)


    def draw(self, screen, offset):
        self.draw_shape(screen, offset, self.color)


    def on_hit(self, target):
        super().on_hit(target)
        self.kill()


class Wave(Projectile):
    # Grows from the owner's position to full size during its lifetime, moves with the owner.
    MIN_SCALE = 0.01

    def __init__(self, weapon, target):
        super().__init__(weapon, target)
        self.lifetime = weapon.definition["projectile_lifetime"]
        self.age = 0
        self.scale_shape(self.MIN_SCALE)


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()
            return
        self.position = self.owner.position.copy()
        self.scale_shape(max(self.age / self.lifetime, self.MIN_SCALE))


    def scale_shape(self, scale):
        self.shape = self.shape_class(**{key: value * scale for key, value in self.shape_values.items()})


    def draw(self, screen, offset):
        self.draw_shape(screen, offset, self.color, 2)


PROJECTILES = {
    "bullet": Bullet,
    "wave": Wave,
}
