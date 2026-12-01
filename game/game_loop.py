import pygame
from game.core.camera import Camera
from game.maps.map import Map
from game.entities.player import Player
from game.entities.enemies.asteroid import Asteroid
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, MAP_WIDTH, MAP_HEIGHT
from game.systems.spawner import AsteroidField
import sys
from game.weapons.shot import Shot
from game.maps.grid import Grid


def delta_time(clock):
    return clock.tick(60) / 1000


def game_loop(updatable, drawable, screen, clock, camera, map, asteroids, player, shots, grid):
    dt = 0.0

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        updatable.update(dt)
        camera.follow(player)
        camera_offset = camera.offset()

        screen.fill("black")
        grid.draw(screen, camera_offset)
        for obj in drawable:
            obj.draw(screen, camera_offset)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("Game over!")
                # sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    asteroid.split()
                    shot.kill()


        pygame.display.flip()
        dt = delta_time(clock)


def run_game():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Map.containers = (drawable,)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    map = Map(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, MAP_WIDTH, MAP_HEIGHT)
    camera = Camera(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, map.rect)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, map.rect)
    asteroid_field = AsteroidField()

    grid = Grid(map.rect)
    

    game_loop(updatable, drawable, screen, clock, camera, map, asteroids, player, shots, grid)