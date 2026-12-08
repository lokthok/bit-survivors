# Smoke test: runs the game without a window for one minute of game time and fails if it crashes.
# It finds what breaks while running (wrong names, missing imports, missing keys in data entries),
# not whether something looks or behaves wrong.
#
# Run from the project folder:
#   uv run python tests/smoke_test.py
#
# How it works
#   SDL_VIDEODRIVER "dummy": pygame draws into memory instead of a window.
#   delta_time is replaced by a fixed 1/60 s, so one minute of game time takes only a few seconds.
#   pygame.event.get is replaced: after FRAMES frames it sends QUIT, game_loop then ends on its own.
#   Nobody presses keys, the player stands still; enemies spawn, shoot, hit and die.
#   random.seed makes every run the same, so a failure can be repeated.

import os
import random
import sys
import traceback
from pathlib import Path

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame
from game import game_loop


FRAMES = 60 * 60
SEED = 0


def main():
    random.seed(SEED)
    frames = 0
    read_events = pygame.event.get

    def events():
        nonlocal frames
        frames += 1
        if frames > FRAMES:
            return [pygame.event.Event(pygame.QUIT)]
        return read_events()

    game_loop.delta_time = lambda clock: 1 / 60
    pygame.event.get = events

    try:
        game_loop.run_game()
    except Exception:
        traceback.print_exc()
        print(f"\nSmoke test FAILED after {frames} of {FRAMES} frames.")
        return 1
    print(f"Smoke test passed: {FRAMES} frames ({FRAMES // 60} s game time) without a crash.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
