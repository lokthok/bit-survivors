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
