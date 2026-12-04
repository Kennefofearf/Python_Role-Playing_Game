def combo_ender_bonus(effect, user, now):
    cooldown_count = sum(1 for ability_id, expires_at in user.cooldowns.items()
                         if expires_at > now and ability_id != "combo_ender")

    return effect.base_dmg * 0.2 * cooldown_count


def perfect_dodge_bonus(user, target, now):
    take_extra_dmg = 0
    bonus_dodge_dmg = 0

    if now <= target.last_attack_time / 20:
        bonus_dodge_dmg = 6 * user.base_evasion

        return bonus_dodge_dmg, take_extra_dmg
    elif now <= target.last_attack_time / 10:
        bonus_dodge_dmg = 3 * user.base_evasion

        return bonus_dodge_dmg, take_extra_dmg
    elif now <= target.last_attack_time / 4:
        bonus_dodge_dmg = 2 * user.base_evasion

        return bonus_dodge_dmg, take_extra_dmg
    else:
        take_extra_dmg = 2

    return bonus_dodge_dmg, take_extra_dmg


GUARD_ABILITIES = {

}