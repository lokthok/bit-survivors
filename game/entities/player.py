import pygame
from game.core.circleshape import CircleShape
from game import settings as s
from game.weapons.shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, s.PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), s.LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += s.PLAYER_TURN_SPEED * dt
    
    def move_up_down(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        speed_vector = s.PLAYER_SPEED * dt
        self.position.y += speed_vector

    def move_left_right(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        speed_vector = s.PLAYER_SPEED * dt
        self.position.x += speed_vector

    def update(self, dt: float) -> None:
        self.shoot_timer -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.move_left_right(-dt)
        if keys[pygame.K_d]:
            self.move_left_right(dt)
        if keys[pygame.K_w]:
            self.move_up_down(-dt)
        if keys[pygame.K_s]:
            self.move_up_down(dt)
    
    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = s.PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * s.PLAYER_SHOOT_SPEED
        shot.velocity = rotated_with_speed_vector