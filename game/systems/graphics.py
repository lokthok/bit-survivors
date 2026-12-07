# Drawing tools shared by several objects.
import pygame


def soften(surface, amount, passes=1):
    # Blur: shrink by amount, enlarge again with smoothing. More passes make it softer and rounder.
    # A transparent surface should be filled in the drawn color with alpha 0 first (not transparent black),
    # otherwise the black mixes into the edges.
    width, height = surface.get_size()
    small = (max(1, width // amount), max(1, height // amount))
    for _ in range(passes):
        surface = pygame.transform.smoothscale(pygame.transform.smoothscale(surface, small), (width, height))
    return surface
