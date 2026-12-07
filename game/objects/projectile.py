import math
import random
import pygame
from game import config as c
from game.systems.presets import get_preset
from game.data.projectiles import PROJECTILE_STYLES
from game.objects.animation import Animation
from game.objects.haze import Haze
from game.objects.game_object import GameObject
from game.systems.shapes import SHAPES, Circle, Rectangle, shrink
from game.systems.graphics import soften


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
        self.style = definition["projectile_style"]
        self.color = PROJECTILE_STYLES[self.style]["color"]
        self.scale = 1
        self.hit_targets = set()
        self.lifetime = definition["projectile_lifetime"]
        self.age = 0
        self.harmless = False    # True: only a visual from now on, the hit check skips it


    def on_hit(self, target):
        # Called by the hit check. Every target is hit at most once.
        if target in self.hit_targets:
            return
        self.hit_targets.add(target)
        target.take_damage(self.damage, self)


    def advance_age(self, dt):
        # Ages the projectile by dt. True once its lifetime is over; what happens then is up to the subclass.
        self.age += dt
        return self.age >= self.lifetime


    def scale_shape(self, scale):
        # Shape (and hitbox) at scale times the size from the entry.
        self.scale = scale
        self.shape = self.shape_class(**{key: value * scale for key, value in self.shape_values.items()})


class Bullet(Projectile):
    # Flies in its direction and turns towards its target by at most turn_rate degrees per second,
    # as long as it is homing. Disappears on the first hit or after its lifetime.
    def __init__(self, weapon, target):
        super().__init__(weapon, target)
        self.speed = weapon.definition["projectile_speed"]
        self.turn_rate = weapon.definition["projectile_turn_rate"]
        self.expire_animation = weapon.definition["projectile_expire_animation"]
        self.hit_animation = weapon.definition["projectile_hit_animation"]
        self.kill_animation = weapon.definition["projectile_kill_animation"]
        self.dissolve_time = weapon.definition["projectile_dissolve_time"]
        self.trail_animation = weapon.definition["projectile_trail_animation"]
        self.trail_timer = 0
        self.pieces_emitted = 0
        self.homing_time = weapon.definition["projectile_homing_time"]
        self.homing = True    # steers towards the target; once False, it stays False
        direction = (target.position - self.position)
        if direction.length() == 0:
            self.direction = pygame.Vector2(0,-1)
        else:
            self.direction = direction.normalize()


    def update(self, dt):
        if self.advance_age(dt):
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
        values = get_preset(self.trail_animation, "trail")
        radius = self.weapon.projectile_radius
        size = max(1, round(values["size"] * 2 * radius))    # Haze takes the size in pixels
        # Puffs are added onto each other: if they lie closer than their size, every point gets light from several.
        # Dimming each puff by spacing / size keeps the trail equally bright for any bullet size and speed.
        spacing = self.speed * values["interval"]
        puff = dict(values, size=size, intensity=values["intensity"] * min(1, spacing / size))
        behind = (values["behind"] + self.weapon.definition["projectile_tail"]) * radius    # behind the flat end
        self.trail_timer -= dt
        while self.trail_timer <= 0:
            back = -self.trail_timer * self.speed
            self.trail_timer += values["interval"]
            side = self.direction.rotate(90) * random.uniform(-values["scatter"], values["scatter"])
            Haze(self.position - self.direction * (behind + back) + side, puff, self.color)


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
        self.emit_pieces(round(get_preset(self.expire_animation, "particles")["count"] * progress))
        self.scale_shape(max(1 - progress, self.MIN_SCALE))


    def emit_pieces(self, total):
        # Creates the pieces of expire_animation up to total, counted over the whole lifetime of the bullet.
        if total <= self.pieces_emitted:
            return
        values = dict(get_preset(self.expire_animation, "particles"), count=total - self.pieces_emitted)
        Animation(self.position, [self.color], values, self.direction * self.speed)
        self.pieces_emitted = total


    def expire(self):
        # End of lifetime: sheds the remaining pieces (all of them if dissolve_time is 0), then leaves the game.
        if self.expire_animation is not None:
            self.emit_pieces(get_preset(self.expire_animation, "particles")["count"])
        self.kill()


    def draw(self, screen, offset):
        image = get_projectile_image(self.weapon.definition, self.scale, self.direction)
        screen.blit(image, image.get_rect(center=self.screen_position(offset)))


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
            Animation(self.position, [self.color], get_preset(animation, "particles"), self.direction * self.speed, carry)
        self.kill()


class Wave(Projectile):
    # Grows from the owner's position to full size during its lifetime, moves with the owner.

    def __init__(self, weapon, target):
        super().__init__(weapon, target)
        self.ring_width = weapon.definition["projectile_ring_width"]
        self.scale_shape(self.MIN_SCALE)


    def update(self, dt):
        if self.advance_age(dt):
            self.kill()
            return
        self.position = self.owner.position.copy()
        self.scale_shape(max(self.age / self.lifetime, self.MIN_SCALE))


    def draw(self, screen, offset):
        # Ring from two shapes, not a line: the shape in the projectile color, the shape shrunk by ring_width
        # punched out (transparent). Drawn larger by PROJECTILE_SUPERSAMPLING and shrunk with smoothing.
        # Rendered every frame, because the wave grows.
        factor = c.PROJECTILE_SUPERSAMPLING
        shape = self.shape_class(**{key: value * self.scale * factor for key, value in self.shape_values.items()})
        width = self.ring_width * factor
        size = math.ceil(2 * shape.bounding_radius) + 2 * factor
        size = math.ceil(size / factor) * factor    # whole multiple, so shrinking does not distort
        center = pygame.Vector2(size / 2, size / 2)
        layer = pygame.Surface((size, size), pygame.SRCALPHA)
        layer.fill((*pygame.Color(self.color)[:3], 0))    # transparent in the ring color: no dark seam when shrinking
        draw_filled(layer, shape, center, self.color)
        if shape.bounding_radius > width:
            draw_filled(layer, shrink(shape, width), center, (*pygame.Color(self.color)[:3], 0))
        image = pygame.transform.smoothscale(layer, (size // factor, size // factor))
        screen.blit(image, image.get_rect(center=self.screen_position(offset)))


projectile_images = {}    # (shape name, shape values, style, tail) -> (body, gloss) at full size, pointing right
rotated_images = {}       # same key plus angle -> finished image (body turned to the angle, gloss on top)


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
    size = math.ceil(size / factor) * factor    # whole multiple, so shrinking does not distort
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
        t = step / steps    # 0 at the edge, almost 1 in the center
        share = min(t / (1 - style["core"]), 1)    # inside core (share of the radius) only center_color
        color = [round(edge + (middle - edge) * share) for edge, middle in zip(style["edge_color"], style["center_color"])]
        draw_body(image, shape, center, step, tail_length, color)

    gloss = None
    if style["highlight"] > 0:
        gloss = pygame.Surface((size, size), pygame.SRCALPHA)
        gloss.fill((255, 255, 255, 0))    # transparent white, not transparent black: blurring would darken the spot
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


def draw_filled(surface, shape, center, color):
    if isinstance(shape, Circle):
        pygame.draw.circle(surface, color, center, shape.radius)
    else:
        pygame.draw.polygon(surface, color, shape.get_points(center))


PROJECTILES = {
    "bullet": Bullet,
    "wave": Wave,
}
