import math
import random
import pygame


class Particle:
    # One square piece of an animation.
    def __init__(self, position, velocity, image):
        self.position = position
        self.velocity = velocity
        self.image = image


class Animation(pygame.sprite.Sprite):
    # Visual effect without hitbox. Not a GameObject: never a target, not part of the hit check.
    # A burst of square particles from one position: they fly apart in small clusters, each cluster in its
    # own random direction, slow down (drag), drift upwards (rise) and fade out until lifetime is over.
    # values: a preset from ANIMATION_DEFINITIONS (data/animations.py). colors: picked at random per particle.
    # velocity: movement of the source (e.g. a bullet), the pieces keep the share "inherit" of it.
    containers: tuple[pygame.sprite.Group, ...]
    _layer = 2    # above enemies and player
    CLUSTER_SPEED_VARIATION = 0.15    # particles of a cluster differ by up to 15 % from the cluster's speed

    def __init__(self, position, colors, values, velocity=(0, 0)):
        super().__init__(*self.containers)
        self.lifetime = values["lifetime"]
        self.drag = values["drag"]
        self.rise = values["rise"]
        self.age = 0
        self.particles = []
        inherited = pygame.Vector2(velocity) * values["inherit"]
        base_angle = pygame.Vector2(1, 0).angle_to(velocity) if pygame.Vector2(velocity).length() > 0 else 0
        remaining = values["count"]
        while remaining > 0:
            cluster_size = min(random.randint(*values["cluster_size"]), remaining)
            remaining -= cluster_size
            side = random.choice((1, -1))    # left or right of the movement
            angle = base_angle + side * random.uniform(*values["burst_angle"])
            speed = random.uniform(*values["speed"])
            for _ in range(cluster_size):
                particle_angle = angle + random.uniform(-values["cluster_spread"], values["cluster_spread"])
                variation = random.uniform(1 - self.CLUSTER_SPEED_VARIATION, 1 + self.CLUSTER_SPEED_VARIATION)
                particle_velocity = pygame.Vector2(speed * variation, 0).rotate(particle_angle) + inherited
                size = random.randint(*values["size"])
                image = pygame.Surface((size, size))
                image.fill(random.choice(colors))
                self.particles.append(Particle(pygame.Vector2(position), particle_velocity, image))


    def update(self, dt):
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()
            return
        slow_down = math.exp(-self.drag * dt)    # the same braking per second at any frame rate
        for particle in self.particles:
            particle.velocity *= slow_down
            particle.velocity.y -= self.rise * dt
            particle.position += particle.velocity * dt


    def draw(self, screen, offset):
        alpha = round(255 * (1 - self.age / self.lifetime))
        for particle in self.particles:
            particle.image.set_alpha(alpha)
            center = pygame.Vector2(round(particle.position.x), round(particle.position.y)) + offset
            screen.blit(particle.image, particle.image.get_rect(center=center))
