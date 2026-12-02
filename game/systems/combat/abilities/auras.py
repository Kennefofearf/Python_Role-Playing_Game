def aura_of_strength_bonus(user):
    bonus = 0

    if (user.has_equipped_ability("aura of strength")
            and "aura of strength" in user.ability_slots.values()):

        return user.base_st * 0.1

    return 0