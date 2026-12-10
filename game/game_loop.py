import pygame
from game import config as c
from game.data.map_data import MAP_DEFINITIONS, MAP_DEFAULTS
from game.objects.game_object import GameObject
from game.objects.map import Map
from game.objects.player import Player
from game.objects.enemy import Enemy
from game.objects.projectile import Projectile
from game.objects.animation import Animation
from game.objects.blast import Blast
from game.objects.haze import Haze
from game.systems.camera import Camera
from game.systems.grid import Grid
from game.systems.spawner import Spawner
from game.systems.collision import separate, block_player
from game.systems.combat import check_hits, heal
from game.systems.definitions import with_defaults
from game.systems.randomness import seed_logic
from game.systems.events import call_subscribers
from game.systems.combat_log import start_combat_log, draw_combat_log


def delta_time(clock):
    return clock.tick() / 1000


def game_loop(screen, clock, updatable, drawable, enemies, projectiles, player, camera, grid):
    dt = 0.0
    # Fixed timestep: the logic always advances by step seconds. Measured time is collected in accumulator
    # and used up in whole steps; what is left over waits for the next frame.
    step = 1 / c.LOGIC_RATE
    accumulator = 0.0
    debug_font = pygame.font.Font(c.GRID_FONT, c.DEBUG_FONT_SIZE)
    debug_label = debug_font.render("DEBUG", True, c.DEBUG_COLOR)
    debug_position = debug_label.get_rect(midtop=(c.SCREEN_WIDTH / 2, c.DEBUG_LABEL_MARGIN))
    combat_log_font = pygame.font.Font(c.GRID_FONT, c.COMBAT_LOG_FONT_SIZE)

    while True:
        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
                player.switch_weapons()
            if c.DEBUG and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    heal(player, 10)

        # Logic: as many fixed steps as fit into the collected time, at most MAX_LOGIC_STEPS
        accumulator += dt
        steps = 0
        while accumulator >= step and steps < c.MAX_LOGIC_STEPS:
            # Remember where everything was before this step, for interpolated drawing
            for obj in GameObject.all_objects:
                obj.previous_position = obj.position.copy()
            updatable.update(step)
            separate(enemies)
            block_player(player, enemies)
            check_hits(projectiles, GameObject.all_objects)
            call_subscribers()
            accumulator -= step
            steps += 1
        # Limit reached: drop the rest, the game slows down for a moment instead of falling behind
        if steps == c.MAX_LOGIC_STEPS:
            accumulator = 0.0
        # Share of a step left over: drawing shows the objects that far between their last two positions
        GameObject.interpolation = accumulator / step

        # Camera
        camera.follow(player)
        camera_offset = camera.offset()

        # Drawing
        screen.fill("black")
        grid.draw(screen, camera_offset)
        # Weapon displays (aim lines) first, so they lie below projectiles, enemies and player
        for obj in drawable:
            for weapon in getattr(obj, "weapons", []):
                weapon.draw(screen, camera_offset)
        for obj in drawable:
            obj.draw(screen, camera_offset)
        # Weapon displays in front (forming projectiles), above enemies and player
        for obj in drawable:
            for weapon in getattr(obj, "weapons", []):
                weapon.draw_front(screen, camera_offset)

        if c.DEBUG:
            for obj in drawable:
                if hasattr(obj, "draw_debug"):
                    obj.draw_debug(screen, camera_offset)
            screen.blit(debug_label, debug_position)
            draw_combat_log(screen, combat_log_font)

        pygame.display.flip()
        dt = delta_time(clock)


def run_game():
    pygame.init()
    # Chance for the game logic starts from LOGIC_SEED (or a new seed), before anything is created
    seed_logic(c.LOGIC_SEED)

    screen = pygame.display.set_mode((c.SCREEN_WIDTH, c.SCREEN_HEIGHT), pygame.SCALED, vsync=1)
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.LayeredUpdates()
    enemies = pygame.sprite.Group()
    projectiles = pygame.sprite.Group()

    Map.containers = (drawable,)
    Player.containers = (updatable, drawable)
    Enemy.containers = (enemies, updatable, drawable)
    Projectile.containers = (projectiles, updatable, drawable)
    Animation.containers = (updatable, drawable)
    Blast.containers = (updatable, drawable)
    Haze.containers = (updatable, drawable)
    Spawner.containers = (updatable,)

    # The complete definition (defaults plus entry) of the map that is played, see MAP_DEFAULTS.
    map_definition = with_defaults("map", c.START_MAP, MAP_DEFINITIONS[c.START_MAP], MAP_DEFAULTS)
    map = Map(c.SCREEN_WIDTH / 2, c.SCREEN_HEIGHT / 2, map_definition)
    camera = Camera(map.get_rect())
    player = Player(c.SCREEN_WIDTH / 2, c.SCREEN_HEIGHT / 2, map.get_rect())
    if map_definition["spawn_enemies"]:
        Spawner(
            map_definition["spawn_enemies"],
            player,
            map.get_rect(),
            map_definition["spawn_distance"],
            map_definition["spawn_interval"],
        )
    # Enemies the map places at fixed cells (place_enemies)
    for placement in map_definition["place_enemies"]:
        x, y = map.cell_center(placement["cell"])
        Enemy(x, y, placement["enemy"], player, placement.get("changed"))

    grid = Grid(map.get_rect(), map_definition)

    start_combat_log()
    game_loop(screen, clock, updatable, drawable, enemies, projectiles, player, camera, grid)
