def apprentice_xp_bonus(user):
    bonus = 0

    equipment = [user.weapon, user.head, user.chest, user.feet]

    for item in equipment:
        if item is None:
            continue

        for node in item.skill_tree["nodes"].values():
            if node["node_id"] == "apprentice":
                if node["points"] > 0:
                    bonus += 1

    return bonus


PASSIVE_XP_EFFECTS = {
    "apprentice": apprentice_xp_bonus,
}


def get_bonus_xp(user):
    bonus = 0

    for extra_xp_func in PASSIVE_XP_EFFECTS.values():
        bonus += extra_xp_func(user)

    return bonus



