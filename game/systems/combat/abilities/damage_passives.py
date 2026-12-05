def raw_numbers_bonus(item):
    max_bonus, min_bonus = 0, 0

    if "raw numbers" in item.skill_tree:
        raw_num_node = item.skill_tree.get("raw numbers")

        if raw_num_node.points > 0:
            max_bonus = 5
            min_bonus = 3

    return max_bonus, min_bonus


PASSIVE_DAMAGE_EFFECTS = {
    "raw numbers": raw_numbers_bonus,
}


def get_bonus_damage(item):
    max_bonus, min_bonus = 0, 0

    for extra_damage_func in PASSIVE_DAMAGE_EFFECTS.values():
        extra_max, extra_min = extra_damage_func(item)

        max_bonus += extra_max
        min_bonus += extra_min

    return max_bonus, min_bonus