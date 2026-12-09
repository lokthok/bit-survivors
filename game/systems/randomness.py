# The two sources of chance in the game.
# logic: everything that changes the game itself (spawns, number of bits from a byte). Started with a seed in
#   run_game(); the same seed and the same inputs give exactly the same game (replays, repeatable tests).
# look: everything that is only seen (particles, trail, charge pieces). Kept apart, so an extra particle
#   never shifts the numbers the logic gets.
# Both are random.Random objects: the same random numbers as the random module, but each with its own sequence.

import random

logic = random.Random()
look = random.Random()


def seed_logic(seed):
    # Starts the logic sequence anew. None picks a new seed. Returns the seed that is used, so it can be recorded.
    if seed is None:
        seed = random.randrange(2**32)
    logic.seed(seed)
    return seed
