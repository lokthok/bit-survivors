def separate(enemies):
    # Pushbox: overlapping enemies are pushed apart, without damage.
    # Each pair is checked once (all against all). With very many enemies, later via a spatial grid.
    enemy_list = list(enemies)
    for i in range(len(enemy_list)):
        for j in range(i + 1, len(enemy_list)):
            a = enemy_list[i]
            b = enemy_list[j]
            diff = b.position - a.position
            dist = diff.length()
            min_dist = a.push_radius + b.push_radius
            if dist == 0 or dist >= min_dist:
                continue
            # Each of the two is pushed away by half the overlap, in opposite directions
            push = diff.normalize() * (min_dist - dist) / 2
            a.position -= push
            b.position += push
