import time

from UI.visual_effects import screen_flash


def perfect_dodge_bonus(user, target, now):
    take_extra_dmg = 0
    bonus_dodge_dmg = 0
    elapsed = now - target.last_attack_time

    if elapsed <= target.attack_cooldown:
        if elapsed >= target.attack_cooldown * 0.95:
            screen_flash(0.5)
            bonus_dodge_dmg = 6 + round(10 * (user.base_evasion / 5))

            return bonus_dodge_dmg, take_extra_dmg
        elif elapsed >= target.attack_cooldown * 0.9:
            user.perfect_dodge_flash_until = time.monotonic() + 0.2
            bonus_dodge_dmg = 3 + round(5 * (user.base_evasion / 5))

            return bonus_dodge_dmg, take_extra_dmg
        elif elapsed >= target.attack_cooldown * 0.8:
            user.perfect_dodge_flash_until = time.monotonic() + 0.2
            bonus_dodge_dmg = 2 + round(2 * (user.base_evasion / 5))

            return bonus_dodge_dmg, take_extra_dmg
        else:
            take_extra_dmg = 2

    return bonus_dodge_dmg, take_extra_dmg


GUARD_ABILITIES = {
    "perfect_dodge": perfect_dodge_bonus,
}


def dodge_result(effect_id, user, target, now):

    if effect_id in GUARD_ABILITIES:
        dodge_res_func = GUARD_ABILITIES[effect_id]
    else:
        return 0, 0

    bonus_dodge_dmg, take_extra_dmg = dodge_res_func(user, target, now)

    return bonus_dodge_dmg, take_extra_dmg