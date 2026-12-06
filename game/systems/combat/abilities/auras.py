def aura_of_strength_bonus(user):
    bonus = 0

    if (user.has_equipped_ability("aura of strength")
            and "aura of strength" in user.ability_slots.values()):

        return user.base_st * 0.1

    return 0


def berserk_aura_bonus(user):
    if (user.has_equipped_ability("berserk aura")
    and "berserk aura" in user.ability_slots.values()):

        return -0.5

    return 1.0


AURA_EFFECTS = {
    "st": [aura_of_strength_bonus],
    "df": [],
    "max_hp": [],
    "attack_cooldown": [berserk_aura_bonus]
}

def get_passive_bonus(user, stat):
    bonus = 0

    for effect in AURA_EFFECTS.get(stat, []):
        bonus += effect(user)

    return bonus


AURA_ABILITIES = {
    "aura of strength": "Aura of Strength",
    "berserk aura": "Berserk Aura",
}