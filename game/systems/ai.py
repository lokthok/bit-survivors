# Enemy AI. Decides movement and may read or control the owner's weapons. Weapons fire on their own.
# AI_TYPES maps ai_type from ENEMY_DEFINITIONS to its class.


class Idle:
    # braindead dummy
    def __init__(self, owner):
        self.owner = owner


    def update(self, dt):
        pass


class Chaser:
    # Moves straight towards the owner's target.
    def __init__(self, owner):
        self.owner = owner


    def update(self, dt):
        if any(weapon.is_rooting() for weapon in self.owner.weapons):
            return
        direction = self.owner.target.position - self.owner.position
        if direction.length_squared() == 0:
            return
        self.owner.position += direction.normalize() * self.owner.speed * dt


class Ranger:
    def __init__(self, owner):
        self.owner = owner


    def update(self, dt):
        if any(weapon.is_rooting() for weapon in self.owner.weapons):
            return
        direction = self.owner.target.position - self.owner.position
        if direction.length() <= self.owner.weapons[0].range - 10:
            return
        self.owner.position += direction.normalize() * self.owner.speed * dt


AI_TYPES = {
    "idle": Idle,
    "chaser": Chaser,
    "ranger": Ranger,
}
