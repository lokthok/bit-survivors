import pygame
from game import settings as s
from game.entities.enemies.enemy import Enemy
from game.core.shapes import Rectangle
from game.core.shapes import Circle


class Bit(Enemy):
    # Inherited from Enemy:
    # - self.position                Vector2     center in world coordinates
    # - self.shape                   Rectangle   hitbox without position (passed in on creation)
    # - self.health                  float       remaining health
    # - collides_with(other)         method      forwards to self.shape with self.position
    # - take_damage(amount, source)  method      subtracts amount, calls die() at zero or below
    # - die()                        method      removes the enemy from all groups
    def __init__(self, x: float, y: float, target) -> None:
        super().__init__(x, y, Rectangle(s.BIT_SIZE, s.BIT_SIZE), s.BIT_HEALTH)
        self.target = target
        self.push_radius = s.BIT_SIZE / 2
        self.speed = s.BIT_SPEED
        self.wave_radius = s.BIT_WAVE_RADIUS
        self.attack_buffer = s.BIT_ATTACK_BUFFER
        self.charge_time = s.BIT_CHARGE_TIME
        self.wave_time = s.BIT_WAVE_TIME
        self.attack_cooldown = s.BIT_ATTACK_COOLDOWN
        self.state = "chase"
        self.state_timer = 0
        self.wave_damage = s.BIT_WAVE_DAMAGE


    def update(self, dt):
        vector = self.target.position - self.position
        distance = vector.length()

        if self.state == "chase":
            self.move_towards_target(dt)
            if distance < self.wave_radius + self.target.radius + self.attack_buffer:
                self.state = "charge"
                self.state_timer = self.charge_time
        
        elif self.state == "charge":
            self.move_towards_target(dt)

            self.state_timer -= dt
            if self.state_timer <= 0:
                self.state = "wave"
                self.state_timer = self.wave_time
        
        elif self.state == "wave":
            progress = 1 - (self.state_timer / self.wave_time)
            radius = progress * self.wave_radius
            
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.state = "cooldown"
                self.state_timer = self.attack_cooldown
        
        elif self.state == "cooldown":
            self.move_towards_target(dt)
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.state = "chase"


    def move_towards_target(self, dt):
        vector = self.target.position - self.position
        if vector.length() == 0:
            return
        direction = vector.normalize()
        self.position += direction * dt * self.speed


    def draw(self, screen, offset):
        screen_pos = self.shape.get_rect(self.position).move(offset)
        pygame.draw.rect(screen, s.BIT_COLOR, screen_pos)
        pygame.draw.rect(screen, s.BIT_BORDER_COLOR, screen_pos, s.LINE_WIDTH)

        if self.state == "wave":
            center = self.position + offset
            pygame.draw.circle(screen, s.BIT_WAVE_COLOR, center, radius, s.LINE_WIDTH)