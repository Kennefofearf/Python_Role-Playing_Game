def collision_check(game_map, blocked_cells, dy, dx, next_y, next_x):
    if not (0 <= next_y < len(game_map) and 0 <= next_x < len(game_map[next_y])):
        return 0, 0

    if game_map[next_y][next_x] in blocked_cells:
        return 0, 0

    return dy, dx


def entity_collision_check(entity, next_y, next_x):
    return (next_y, next_x) == tuple(entity.position)