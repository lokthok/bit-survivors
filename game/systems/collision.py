def separate(objects):
    # Overlapping objects are pushed apart, without damage. Uses the real shapes (GameObject.get_push).
    # Each pair is checked once (all against all). With very many objects, later via a spatial grid.
    object_list = list(objects)
    for i in range(len(object_list)):
        for j in range(i + 1, len(object_list)):
            a = object_list[i]
            b = object_list[j]
            push = a.get_push(b)
            if push is None:
                continue
            # Each of the two is pushed away by half the overlap, in opposite directions
            a.position -= push / 2
            b.position += push / 2


def block_player(player, enemies):
    # Enemies cannot push the player. The player pushes enemies at half speed:
    # if he moved into an enemy this frame, half of his movement is taken back.
    # Then every overlapping enemy is pushed fully out of the player.
    pushing = any(
        (push := player.get_push(enemy)) is not None and push.dot(player.last_move) > 0
        for enemy in enemies
    )
    if pushing:
        player.position -= player.last_move / 2
        player.clamp_to_bounds()

    for enemy in enemies:
        push = player.get_push(enemy)
        if push is not None:
            enemy.position += push
