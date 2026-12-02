def combo_ender_bonus(effect, user, target, now):
    cooldown_count = sum(1 for ability_id, expires_at in user.cooldowns.items()
                         if expires_at > now and ability_id != "combo_ender")

    return effect.base_dmg * 0.2 * cooldown_count