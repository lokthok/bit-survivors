import pygame
import pygame.gfxdraw
from game.systems.presets import get_preset, get_style
from game.systems.graphics import get_projectile_image
from game.systems.randomness import look


class ChargeDisplay:
    # Everything a weapon draws while it charges: aim lines below the objects, the forming projectile
    # and the pieces flying into the muzzle above them. Only drawing, no game logic.
    # Reads state, timer, charge_time, chosen_targets and muzzle() from its weapon; the weapon calls
    # start() when charging begins and forwards draw() and draw_front().
    #
    # AIM_GLOW: aim line layers, (width as multiple of aim_line_width, opacity), wide and faint first.
    AIM_GLOW = ((3, 50), (1, 100))

    def __init__(self, weapon):
        definition = weapon.definition
        self.weapon = weapon
        self.aim_line = definition["aim_line"]
        self.aim_line_colors = definition["aim_line_colors"]
        self.aim_line_width = definition["aim_line_width"]
        self.charge_animation = definition["charge_animation"]
        # gather_pieces: per chosen target a list of (start offset from the muzzle, image).
        self.gather_pieces = []


    def start(self):
        # Pieces for every chosen target, each at a random angle and distance around the muzzle.
        # Only their offsets are stored: the muzzle moves, the pieces are drawn relative to it.
        self.gather_pieces = []
        if self.charge_animation is None:
            return
        values = get_preset(self.charge_animation, "gather")
        for _ in self.weapon.chosen_targets:
            pieces = []
            for _ in range(values["count"]):
                start = pygame.Vector2(look.uniform(*values["distance"]), 0).rotate(look.uniform(0, 360))
                size = look.randint(*values["size"])
                image = pygame.Surface((size, size))
                image.fill(get_style(self.weapon.definition["projectile_style"])["effect_color"])
                pieces.append((start, image))
            self.gather_pieces.append(pieces)


    def draw(self, screen, offset):
        # Below everything else: aim lines.
        if self.aim_line and self.weapon.state == "charging":
            for target in self.weapon.chosen_targets:
                self.draw_aim_line(screen, offset, target)


    def draw_aim_line(self, screen, offset, target):
        # Long, thin rectangles from the owner to the target, not a line: filled shapes with smoothed edges.
        # A wide, faint one below a narrow, strong one looks soft without blurring every frame.
        # The color goes from the first to the second of aim_line_colors while charging (e.g. yellow to red).
        weapon = self.weapon
        start = weapon.owner.drawn_position() + offset
        end = target.drawn_position() + offset
        along = end - start
        if along.length() == 0:
            return
        progress = 1 - weapon.timer / weapon.charge_time if weapon.charge_time > 0 else 1
        first, second = self.aim_line_colors
        color = [round(a + (b - a) * progress) for a, b in zip(first, second)]
        for width_factor, opacity in self.AIM_GLOW:
            side = along.normalize().rotate(90) * (self.aim_line_width * width_factor / 2)
            points = [(round(p.x), round(p.y)) for p in (start + side, end + side, end - side, start - side)]
            pygame.gfxdraw.filled_polygon(screen, points, (*color, opacity))
            pygame.gfxdraw.aapolygon(screen, points, (*color, opacity))


    def draw_front(self, screen, offset):
        # Above the objects: the projectile forming at the muzzle, so the owner does not cover it.
        weapon = self.weapon
        if self.charge_animation is not None and weapon.state == "charging" and weapon.charge_time > 0:
            for target, pieces in zip(weapon.chosen_targets, self.gather_pieces):
                self.draw_gather(screen, offset, target, pieces)
                self.draw_forming(screen, offset, target)


    def draw_gather(self, screen, offset, target, pieces):
        # Pieces fade in around the muzzle and fly into it, arriving when charging is done.
        progress = 1 - self.weapon.timer / self.weapon.charge_time
        values = get_preset(self.charge_animation, "gather")
        fade_in = values["fade_in"]
        visible = 1 if fade_in <= 0 else min(progress / fade_in, 1)
        alpha = round(255 * values["opacity"] * visible)
        muzzle, _ = self.weapon.muzzle(target, drawn=True)
        for start, image in pieces:
            position = muzzle + start * (1 - progress)
            center = pygame.Vector2(round(position.x), round(position.y)) + offset
            image.set_alpha(alpha)
            screen.blit(image, image.get_rect(center=center))


    def draw_forming(self, screen, offset, target):
        # The projectile forming at the muzzle while charging: grows from nothing to full size.
        # Only a drawing, no hitbox. The muzzle follows owner and target every frame.
        progress = 1 - self.weapon.timer / self.weapon.charge_time
        position, direction = self.weapon.muzzle(target, drawn=True)
        image = get_projectile_image(self.weapon.definition, max(progress, 0.01), direction)
        center = pygame.Vector2(round(position.x), round(position.y)) + offset
        screen.blit(image, image.get_rect(center=center))
