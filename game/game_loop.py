import pygame
from game.core.camera import Camera
from game.maps.map import Map
from game.entities.player import Player
from game.entities.enemies.bit import Bit
from game import settings as s
from game.systems.spawner import Spawner
from game.systems.separation import separate
import sys
from game.weapons.bullet import Bullet
from game.maps.grid import Grid
from game.weapons.weapon import Weapon


def delta_time(clock):
    return clock.tick() / 1000


def game_loop(updatable, drawable, screen, clock, camera, map, bits, player, bullets, grid):
    dt = 0.0

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        updatable.update(dt)
        separate(bits)
        camera.follow(player)
        camera_offset = camera.offset()

        screen.fill("black")
        grid.draw(screen, camera_offset)
        for obj in drawable:
            obj.draw(screen, camera_offset)

        # Debug
        if s.DEBUG:
            for obj in drawable:
                if hasattr(obj, "draw_debug"):
                    obj.draw_debug(screen, camera_offset)

        # Hits: bullet and enemy disappear. Later via take_damage() in the enemy class.
        # Contact damage to the player follows with player health.
        for bit in bits:
            for bullet in bullets:
                if bit.collides_with(bullet):
                    bit.kill()
                    bullet.kill()
                    break


        pygame.display.flip()
        dt = delta_time(clock)


def run_game():
    pygame.init()

    screen = pygame.display.set_mode((s.SCREEN_WIDTH, s.SCREEN_HEIGHT), pygame.SCALED, vsync=1)
    clock = pygame.time.Clock()


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.LayeredUpdates()
    bits = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    Map.containers = (drawable,)
    Player.containers = (updatable, drawable)
    Bit.containers = (bits, updatable, drawable)
    Spawner.containers = (updatable,)
    Bullet.containers = (bullets, updatable, drawable)

    map = Map(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, s.MAP_WIDTH, s.MAP_HEIGHT)
    camera = Camera(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, map.get_rect())
    player = Player(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, map.get_rect())
    weapon = Weapon(player, s.RIFLE_COOLDOWN, s.RIFLE_DAMAGE, s.RIFLE_RANGE, s.RIFLE_PROJECTILE_COUNT, bits)
    player.weapons.append(weapon)
    spawner = Spawner(Bit, player, s.SPAWN_INTERVAL)

    grid = Grid(map.get_rect())
    

    game_loop(updatable, drawable, screen, clock, camera, map, bits, player, bullets, grid)