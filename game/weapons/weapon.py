import pygame
from game import settings as s
from game.weapons.bullet import Bullet


class Weapon:
    def __init__(self, owner, cooldown, damage, range, projectile_count, targets):
        self.owner = owner
        self.cooldown = cooldown
        self.damage = damage
        self.range = range
        self.projectile_count = projectile_count
        self.targets = targets

        self.timer = 0


    def update(self, dt: float) -> None:
        self.timer -= dt
        # Feuert automatisch im eigenen Intervall auf den nächsten Gegner in Reichweite
        if self.timer > 0:
            return
        in_range = [t for t in self.targets if self.owner.position.distance_to(t.position) <= self.range]
        if len(in_range) == 0:
            return
        # distance_squared_to reicht zum Vergleichen und spart die Wurzel
        nearest = min(in_range, key=lambda enemy: self.owner.position.distance_squared_to(enemy.position))
        direction = nearest.position - self.owner.position
        if direction.length() == 0:
            return
        bullet = Bullet(self.owner.position.x, self.owner.position.y, nearest)
        self.timer = self.cooldown