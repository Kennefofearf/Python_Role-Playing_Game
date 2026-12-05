def vault_movement(user, target):
    uy, ux = user.position
    ty, tx = target.position
    y, x = (0, 0)

    if uy == ty:
        if ux > tx:
            x += 2
        elif ux < tx:
            x -= 2
    elif ux == tx:
        if uy > ty:
            y -= 2
        elif uy < ty:
            y += 2
    else:
        return y, x

    return y, x


MOVEMENT_EFFECTS = {
    "movement_vault": vault_movement,
}


def movement_bonus(effect_id, user, target):

    movement_func = MOVEMENT_EFFECTS.get(effect_id)

    if movement_func is None:
        return 0, 0

    return movement_func(user, target)