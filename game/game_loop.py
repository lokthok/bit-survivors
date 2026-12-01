import pygame
from game.core.camera import Camera
from game.maps.map import Map
from game.entities.player import Player
from game.entities.enemies.bit import Bit
from game import settings as s
from game.systems.spawner import Spawner
from game.systems.separation import separate
import sys
from game.weapons.shot import Shot
from game.maps.grid import Grid


def delta_time(clock):
    return clock.tick() / 1000


def game_loop(updatable, drawable, screen, clock, camera, map, bits, player, shots, grid):
    dt = 0.0

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        updatable.update(dt)
        separate(bits)
        player.shoot(bits)
        camera.follow(player)
        camera_offset = camera.offset()

        screen.fill("black")
        grid.draw(screen, camera_offset)
        for obj in drawable:
            obj.draw(screen, camera_offset)

        # Treffer: Schuss und Gegner verschwinden. Später über take_damage() in der Gegnerklasse.
        # Kontaktschaden am Spieler folgt mit den Lebenspunkten.
        for bit in bits:
            for shot in shots:
                if bit.collides_with(shot):
                    bit.kill()
                    shot.kill()
                    break


        pygame.display.flip()
        dt = delta_time(clock)


def run_game():
    pygame.init()

    screen = pygame.display.set_mode((s.SCREEN_WIDTH, s.SCREEN_HEIGHT), pygame.SCALED, vsync=1)
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    bits = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Map.containers = (drawable,)
    Player.containers = (updatable, drawable)
    Bit.containers = (bits, updatable, drawable)
    Spawner.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    map = Map(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, s.MAP_WIDTH, s.MAP_HEIGHT)
    camera = Camera(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, map.get_rect())
    player = Player(s.SCREEN_WIDTH / 2, s.SCREEN_HEIGHT / 2, map.get_rect())
    spawner = Spawner(Bit, player, 1.0)

    grid = Grid(map.get_rect())
    

    game_loop(updatable, drawable, screen, clock, camera, map, bits, player, shots, grid)