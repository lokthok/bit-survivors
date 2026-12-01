import pygame
from game.core.circleshape import CircleShape
from game import settings as s
from game.weapons.shot import Shot


class Player(CircleShape):
    # Inherited from CircleShape:
    # - self.position          Vector2   Mittelpunkt in Weltkoordinaten
    # - self.velocity          Vector2   Geschwindigkeit
    # - self.radius            float     Radius der Hitbox (hier s.PLAYER_RADIUS)
    # - collides_with(other)   method    Kreis-Kollision über Abstand der Mittelpunkte
    def __init__(self, x, y, bounds):
        super().__init__(x, y, s.PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0
        self.facing = pygame.Vector2(0, -1)
        self.bounds = bounds


    def triangle(self, offset) -> list[pygame.Vector2]:
        screen_pos = self.screen_position(offset)
        forward = self.facing
        right = self.facing.rotate(self.rotation + 90) * self.radius / 1.2
        a = screen_pos + forward * self.radius
        b = screen_pos - forward * self.radius - right
        c = screen_pos - forward * self.radius + right
        return [a, b, c]


    def draw(self, screen, offset):
        a, b, c = self.triangle(offset)  # a = Spitze, b und c = hintere Ecken
        pygame.draw.polygon(screen, s.PLAYER_COLOR, [a, b, c])
        pygame.draw.lines(screen, s.PLAYER_BORDER_COLOR, False, [b, a, c], s.LINE_WIDTH)
        pygame.draw.line(screen, s.PLAYER_BACK_COLOR, b, c, s.LINE_WIDTH)


    def get_facing(self, keys) -> pygame.Vector2:
        facing = pygame.Vector2(
            keys[pygame.K_d] - keys[pygame.K_a],
            keys[pygame.K_s] - keys[pygame.K_w],
        )
        return facing


    def move(self, dt: float) -> None:
        speed_vector = self.facing * s.PLAYER_SPEED * dt
        self.position += speed_vector
        self.position.x = pygame.math.clamp(self.position.x, self.bounds.left + self.radius, self.bounds.right - self.radius)
        self.position.y = pygame.math.clamp(self.position.y, self.bounds.top + self.radius, self.bounds.bottom - self.radius)


    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        facing = self.get_facing(keys)
        if facing != (0, 0):
            facing = facing.normalize()
            self.facing = facing
            self.move(dt)
           
        self.shoot_timer -= dt


    def shoot(self, targets):
        # Feuert automatisch im eigenen Intervall auf den nächsten Gegner in Reichweite
        if self.shoot_timer > 0:
            return
        in_range = [t for t in targets if self.position.distance_to(t.position) <= s.PLAYER_ATTACK_RANGE]
        if len(in_range) == 0:
            return
        # distance_squared_to reicht zum Vergleichen und spart die Wurzel
        nearest = min(in_range, key=lambda enemy: self.position.distance_squared_to(enemy.position))
        direction = nearest.position - self.position
        if direction.length() == 0:
            return
        self.shoot_timer = s.PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y, nearest)