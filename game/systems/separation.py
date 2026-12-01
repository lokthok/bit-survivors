def separate(enemies):
    # Pushbox: Überlappende Gegner werden auseinandergeschoben, ohne Schaden.
    # Jedes Paar wird einmal geprüft (jeder gegen jeden). Bei sehr vielen Gegnern später über ein räumliches Raster.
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
            # Jeder der beiden wird um die Hälfte der Überlappung weggeschoben, in entgegengesetzte Richtungen
            push = diff.normalize() * (min_dist - dist) / 2
            a.position -= push
            b.position += push
