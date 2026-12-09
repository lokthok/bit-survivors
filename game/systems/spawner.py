import pygame
from game.objects.enemy import Enemy
from game.systems.randomness import logic


class Spawner(pygame.sprite.Sprite):
    # Spawns an enemy every interval seconds, its type picked at random from enemy_names,
    # at spawn_distance from the target in a random direction, always inside the map.
    containers: tuple[pygame.sprite.Group, ...]
    MAX_ATTEMPTS = 20

    def __init__(self, enemy_names, target, bounds, spawn_distance, spawn_interval) -> None:
        super().__init__(*self.containers)
        self.enemy_names = list(enemy_names)
        self.target = target
        self.bounds = bounds
        self.spawn_distance = spawn_distance
        self.interval = spawn_interval
        self.spawn_timer = 0.0


    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer < self.interval:
            return
        self.spawn_timer -= self.interval

        position = self.find_position()
        if position is None:
            return
        Enemy(position.x, position.y, logic.choice(self.enemy_names), self.target)


    def find_position(self):
        # Random direction; directions that end outside the map are discarded.
        for _ in range(self.MAX_ATTEMPTS):
            angle = logic.uniform(0, 360)
            position = self.target.position + pygame.Vector2(self.spawn_distance, 0).rotate(angle)
            if self.bounds.collidepoint(position.x, position.y):
                return position
        return None
