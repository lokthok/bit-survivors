# Combat log: subscribes to the combat events and writes one readable line per event, in the terminal
# and, in debug mode, at the bottom left of the window (the latest COMBAT_LOG_LINES lines).
import pygame
from game import config as c
from game.systems.events import add_subscriber


# The latest lines, oldest first, for the display in the window
recent_lines = []


def write_line(line):
    print(line)
    recent_lines.append(line)
    if len(recent_lines) > c.COMBAT_LOG_LINES:
        recent_lines.pop(0)


def draw_combat_log(screen, font):
    if not recent_lines:
        return
    images = [font.render(line, True, c.COMBAT_LOG_COLOR) for line in recent_lines]
    line_height = font.get_linesize()
    padding = c.COMBAT_LOG_PADDING

    # Half-transparent box behind the lines, as wide as the longest line
    width = max(image.get_width() for image in images) + 2 * padding
    height = len(images) * line_height + 2 * padding
    box = pygame.Surface((width, height), pygame.SRCALPHA)
    box.fill(c.COMBAT_LOG_BACKGROUND)
    left = c.COMBAT_LOG_MARGIN
    top = c.SCREEN_HEIGHT - c.COMBAT_LOG_MARGIN - height
    screen.blit(box, (left, top))

    # Oldest line at the top, newest at the bottom
    for i, image in enumerate(images):
        screen.blit(image, (left + padding, top + padding + i * line_height))


def name_of(obj):
    # Enemies carry their name from the data (bit, byte), everything else is named by its class
    if hasattr(obj, "name"):
        return obj.name.capitalize()
    return type(obj).__name__


def log_hit(data):
    attacker = name_of(data["source"].owner)
    target = name_of(data["target"])
    weapon = data["source"].weapon.name
    write_line(f"{attacker} hits {target} ({weapon}): {data['amount']} damage, {data['health']} health left")


def log_hit_ignored(data):
    attacker = name_of(data["source"].owner)
    target = name_of(data["target"])
    weapon = data["source"].weapon.name
    write_line(f"{attacker} hits {target} ({weapon}): {data['amount']} damage ignored, {data['reason']}")


def log_healed(data):
    write_line(f"{name_of(data['target'])} healed by {data['amount']}, {data['health']} health")


def log_refilled(data):
    write_line(f"{name_of(data['target'])} refilled to {data['health']} health ({data['reason']})")


def log_died(data):
    write_line(f"{name_of(data['target'])} died")


def log_target_selected(data):
    shooter = name_of(data["owner"])
    target = name_of(data["target"])
    weapon = data["weapon"].name
    write_line(f"{shooter} targets {target} ({weapon}), firing in {data['charge_time']} s")


def log_fired(data):
    shooter = name_of(data["owner"])
    target = name_of(data["target"])
    weapon = data["weapon"].name
    write_line(f"{shooter} fires at {target} ({weapon})")


def log_spawned(data):
    write_line(f"{name_of(data['target'])} spawned with {data['health']} health")


def log_expired(data):
    write_line(f"{name_of(data['owner'])}'s {type(data['projectile']).__name__} expired ({data['weapon'].name})")


def start_combat_log():
    add_subscriber("hit", log_hit)
    add_subscriber("hit_ignored", log_hit_ignored)
    add_subscriber("healed", log_healed)
    add_subscriber("refilled", log_refilled)
    add_subscriber("died", log_died)
    add_subscriber("target_selected", log_target_selected)
    add_subscriber("fired", log_fired)
    add_subscriber("spawned", log_spawned)
    add_subscriber("expired", log_expired)
