import math
import pygame
from game.objects.game_object import GameObject
from game.systems.randomness import look


class Particle:
    # One square piece of an animation.
    def __init__(self, position, velocity, image):
        self.position = position
        # previous: position before the last logic step, for interpolated drawing
        self.previous = position.copy()
        self.velocity = velocity
        self.image = image


class Animation(pygame.sprite.Sprite):
    # Visual effect without hitbox. Not a GameObject: never a target, not part of the hit check.
    # A burst of square particles from one position: they fly apart in small clusters, each cluster in its
    # own random direction, slow down (drag), drift upwards (rise) and fade out until lifetime is over.
    # values: a preset from ANIMATION_DEFINITIONS (data/animation_data.py). colors: picked at random per particle.
    # velocity: movement of the source (e.g. a bullet), the pieces keep the share "inherit" of it.
    # carry: movement the pieces share all the time, unbraked (e.g. of a hit enemy, so they stay outside of it).
    containers: tuple[pygame.sprite.Group, ...]
    # _layer: above enemies and player.
    # CLUSTER_SPEED_VARIATION: particles of a cluster differ by up to 15 % from the cluster's speed.
    _layer = 2
    CLUSTER_SPEED_VARIATION = 0.15

    def __init__(self, position, colors, values, velocity=(0, 0), carry=(0, 0)):
        super().__init__(*self.containers)
        self.lifetime = values["lifetime"]
        self.drag = values["drag"]
        self.rise = values["rise"]
        self.appear_delay = values["appear_delay"]
        self.hold = values["hold"]
        self.carry = pygame.Vector2(carry)
        self.age = 0
        self.particles = []
        inherited = pygame.Vector2(velocity) * values["inherit"]
        base_angle = pygame.Vector2(1, 0).angle_to(velocity) if pygame.Vector2(velocity).length() > 0 else 0
        # Core: a tight bundle in one direction (core_angle relative to the movement), e.g. straight back.
        for _ in range(values["core_count"]):
            angle = base_angle + values["core_angle"] + look.uniform(-values["core_spread"], values["core_spread"])
            self.add_particle(position, angle, look.uniform(*values["speed"]), inherited, colors, values)
        # The rest in small clusters, each in its own direction within burst_angle.
        remaining = values["count"]
        while remaining > 0:
            cluster_size = min(look.randint(*values["cluster_size"]), remaining)
            remaining -= cluster_size
            # Left or right of the movement
            side = look.choice((1, -1))
            angle = base_angle + side * look.uniform(*values["burst_angle"])
            speed = look.uniform(*values["speed"])
            for _ in range(cluster_size):
                particle_angle = angle + look.uniform(-values["cluster_spread"], values["cluster_spread"])
                variation = look.uniform(1 - self.CLUSTER_SPEED_VARIATION, 1 + self.CLUSTER_SPEED_VARIATION)
                self.add_particle(position, particle_angle, speed * variation, inherited, colors, values)


    def add_particle(self, position, angle, speed, inherited, colors, values):
        velocity = pygame.Vector2(speed, 0).rotate(angle) + inherited
        size = look.randint(*values["size"])
        image = pygame.Surface((size, size))
        image.fill(look.choice(colors))
        self.particles.append(Particle(pygame.Vector2(position), velocity, image))


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()
            return
        for particle in self.particles:
            particle.previous = particle.position.copy()
            particle.position += self.carry * dt
        if self.appear_delay <= self.age < self.appear_delay + self.hold:
            # Freeze frame: visible, standing still (apart from carry)
            return
        # The same braking per second at any frame rate
        slow_down = math.exp(-self.drag * dt)
        for particle in self.particles:
            particle.velocity *= slow_down
            particle.velocity.y -= self.rise * dt
            particle.position += particle.velocity * dt


    def draw(self, screen, offset):
        # Invisible until appear_delay, then full opacity until the hold ends, then fading out until lifetime.
        if self.age < self.appear_delay:
            return
        fade_start = self.appear_delay + self.hold
        fade_time = self.lifetime - fade_start
        if self.age < fade_start or fade_time <= 0:
            alpha = 255
        else:
            alpha = round(255 * (1 - (self.age - fade_start) / fade_time))
        for particle in self.particles:
            particle.image.set_alpha(alpha)
            position = particle.previous.lerp(particle.position, GameObject.interpolation)
            center = pygame.Vector2(round(position.x), round(position.y)) + offset
            screen.blit(particle.image, particle.image.get_rect(center=center))
