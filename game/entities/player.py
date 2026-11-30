import pygame
from game.core.circleshape import CircleShape
from game import settings as s
from game.weapons.shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, s.PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0
        self.facing = pygame.Vector2(0, -1)

    def triangle(self) -> list[pygame.Vector2]:
        forward = self.facing
        right = self.facing.rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), s.LINE_WIDTH)

    def get_facing(self, keys) -> pygame.Vector2:
        facing = pygame.Vector2(
            keys[pygame.K_d] - keys[pygame.K_a],
            keys[pygame.K_s] - keys[pygame.K_w],
        )
        return facing
    
    def move(self, dt: float) -> None:
        speed_vector = self.facing * s.PLAYER_SPEED * dt
        self.position += speed_vector


    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        facing = self.get_facing(keys)
        if facing != (0, 0):
            facing = facing.normalize()
            self.facing = facing
            self.move(dt)
           
        self.shoot_timer -= dt

 

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = s.PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * s.PLAYER_SHOOT_SPEED
        shot.velocity = rotated_with_speed_vector