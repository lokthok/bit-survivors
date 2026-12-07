import random
import pygame
from game.data.animations import ANIMATION_DEFINITIONS
from game.objects.animation import Animation
from game.objects.haze import Haze
from game.objects.game_object import GameObject
from game.systems.shapes import SHAPES


class Projectile(GameObject):
    # Attack object created by a weapon. Values come from the weapon's entry (projectile_*).
    # Inherited from GameObject:
    # - self.position, self.shape, draw_shape(), screen_position(), collides_with(), get_push()
    MIN_SCALE = 0.01

    def __init__(self, weapon, target):
        definition = weapon.definition
        self.shape_class = SHAPES[definition["projectile_shape"]]
        self.shape_values = definition["projectile_shapes"][definition["projectile_shape"]]
        owner = weapon.owner
        position, _ = weapon.muzzle(target)    # starts at the muzzle, muzzle_offset 0 = owner's center
        super().__init__(position.x, position.y, self.shape_class(**self.shape_values))

        self.weapon = weapon
        self.owner = owner
        self.target = target
        self.damage = weapon.damage
        self.tags = set(weapon.tags)
        self.target_tags = set(owner.target_tags)
        self.reach = set(weapon.reach)
        self.color = definition["projectile_color"]
        self.hit_targets = set()
        self.harmless = False    # True: only a visual from now on, the hit check skips it


    def on_hit(self, target):
        # Called by the hit check. Every target is hit at most once.
        if target in self.hit_targets:
            return
        self.hit_targets.add(target)
        target.take_damage(self.damage, self)


    def scale_shape(self, scale):
        # Shape (and hitbox) at scale times the size from the entry.
        self.shape = self.shape_class(**{key: value * scale for key, value in self.shape_values.items()})


class Bullet(Projectile):
    # Flies in its direction and turns towards its target by at most turn_rate degrees per second,
    # as long as it is homing. Disappears on the first hit or after its lifetime.
    def __init__(self, weapon, target):
        super().__init__(weapon, target)
        self.speed = weapon.definition["projectile_speed"]
        self.turn_rate = weapon.definition["projectile_turn_rate"]
        self.lifetime = weapon.definition["projectile_lifetime"]
        self.expire_animation = weapon.definition["projectile_expire_animation"]
        self.hit_animation = weapon.definition["projectile_hit_animation"]
        self.kill_animation = weapon.definition["projectile_kill_animation"]
        self.dissolve_time = weapon.definition["projectile_dissolve_time"]
        self.trail_animation = weapon.definition["projectile_trail_animation"]
        self.trail_timer = 0
        self.pieces_emitted = 0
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
            self.expire()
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
        self.leave_trail(dt)
        self.dissolve()


    def leave_trail(self, dt):
        # While flying (not dissolving), leaves a puff of trail_animation behind itself every interval seconds,
        # slightly scattered sideways. Puffs that were due during this frame are placed where the bullet was
        # at that moment (back), so they stay evenly spaced at any frame rate.
        if self.trail_animation is None or self.harmless:
            return
        values = ANIMATION_DEFINITIONS[self.trail_animation]
        self.trail_timer -= dt
        while self.trail_timer <= 0:
            back = -self.trail_timer * self.speed
            self.trail_timer += values["interval"]
            side = self.direction.rotate(90) * random.uniform(-values["scatter"], values["scatter"])
            Haze(self.position - self.direction * (values["behind"] + back) + side, values, self.color)


    def dissolve(self):
        # During the last dissolve_time seconds the bullet is harmless, shrinks and sheds the pieces of
        # expire_animation bit by bit. The pieces keep only part of its speed (inherit), so they stay behind.
        if self.expire_animation is None or self.dissolve_time <= 0:
            return
        start = self.lifetime - self.dissolve_time
        if self.age < start:
            return
        self.harmless = True
        progress = min((self.age - start) / self.dissolve_time, 1)
        self.emit_pieces(round(ANIMATION_DEFINITIONS[self.expire_animation]["count"] * progress))
        self.scale_shape(max(1 - progress, self.MIN_SCALE))


    def emit_pieces(self, total):
        # Creates the pieces of expire_animation up to total, counted over the whole lifetime of the bullet.
        if total <= self.pieces_emitted:
            return
        values = dict(ANIMATION_DEFINITIONS[self.expire_animation], count=total - self.pieces_emitted)
        Animation(self.position, [self.color], values, self.direction * self.speed)
        self.pieces_emitted = total


    def expire(self):
        # End of lifetime: sheds the remaining pieces (all of them if dissolve_time is 0), then leaves the game.
        if self.expire_animation is not None:
            self.emit_pieces(ANIMATION_DEFINITIONS[self.expire_animation]["count"])
        self.kill()


    def draw(self, screen, offset):
        self.draw_shape(screen, offset, self.color)


    def on_hit(self, target):
        # Impact at the point of impact, then the bullet is gone. If the hit killed the target,
        # kill_animation (e.g. pieces flying on through), otherwise hit_animation, carried along with
        # the target so it cannot run into its own splinters. None for none.
        super().on_hit(target)
        if target.alive():
            animation, carry = self.hit_animation, target.velocity
        else:
            animation, carry = self.kill_animation, (0, 0)
        if animation is not None:
            Animation(self.position, [self.color], ANIMATION_DEFINITIONS[animation], self.direction * self.speed, carry)
        self.kill()


class Wave(Projectile):
    # Grows from the owner's position to full size during its lifetime, moves with the owner.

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


    def draw(self, screen, offset):
        self.draw_shape(screen, offset, self.color, 2)


PROJECTILES = {
    "bullet": Bullet,
    "wave": Wave,
}
