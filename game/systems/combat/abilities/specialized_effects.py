import random

def combo_ender_bonus(effect, user, now):
    cooldown_count = sum(1 for ability_id, expires_at in user.cooldowns.items()
                         if expires_at > now and ability_id != "combo_ender")

    return effect.base_dmg * 0.2 * cooldown_count


def all_or_nothing_bonus(effect, user, now):
    if user.weapon:

        aon_dmg = (effect.base_dmg + (random.randint((user.weapon.min_dmg + user.st),
                       (user.weapon.max_dmg + user.st)))) * 20

        user.inventory[user.weapon] = None
        user.weapon = None

    return aon_dmg
