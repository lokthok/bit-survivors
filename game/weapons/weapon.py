from game.weapons.bullet import Bullet


class Weapon:
    def __init__(self, owner, cooldown: float, damage: float, range: float,
                 projectile_count: int, targets) -> None:
        self.owner = owner
        self.cooldown = cooldown
        self.damage = damage
        self.range = range
        self.projectile_count = projectile_count
        self.targets = targets

        self.timer = 0

    def update(self, dt: float) -> None:
        # Cooldown
        self.timer -= dt
        if self.timer > 0:
            return

        # Target selection
        in_range = [
            t for t in self.targets
            if self.owner.position.distance_squared_to(t.position) <= self.range ** 2
        ]
        if not in_range:
            return

        targets_in_order = sorted(
            in_range,
            key=lambda enemy: self.owner.position.distance_squared_to(enemy.position),
        )

        # Volley
        for target in targets_in_order[:self.projectile_count]:
            if target.position == self.owner.position:
                continue
            Bullet(self.owner.position.x, self.owner.position.y, target)

        self.timer = self.cooldown
