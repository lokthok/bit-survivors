import pygame
from game.data.input_data import KEY_BINDINGS

events = [
    pygame.event.Event(pygame.MOUSEMOTION, pos=(400, 300)),
    pygame.event.Event(pygame.KEYDOWN, key=pygame.K_t),
]


def get_actions(events):
    actions = []
