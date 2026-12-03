from data.affix_data import ALL_AFFIXES
from modules.item_module import Item
from systems.items.item_scaling import get_item_level_multiplier, get_base_dmg_multiplier
from systems.combat.abilities.damage_passives import get_bonus_damage


class Weapon(Item):

    def __init__(self):
        super().__init__()

        self.base_min_dmg = 0
        self.base_max_dmg = 0
        self.attack_cooldown = 1

    @property
    def min_dmg(self):
        bonus = 0

        for affix_id in self.affixes:
            affix = ALL_AFFIXES.get(affix_id)
            multiplier = get_item_level_multiplier(self.item_lvl, affix.rarity)
            bonus += round(affix.min_dmg * multiplier)

        base_multiplier = get_base_dmg_multiplier(self.item_lvl)
        scaled_base = round(self.base_min_dmg * base_multiplier)

        _, min_bonus = get_bonus_damage(self)

        return scaled_base + bonus + min_bonus

    @property
    def max_dmg(self):
        bonus = 0

        for affix_id in self.affixes:
            affix = ALL_AFFIXES.get(affix_id)
            multiplier = get_item_level_multiplier(self.item_lvl, affix.rarity)
            bonus += round(affix.max_dmg * multiplier)

        base_multiplier = get_base_dmg_multiplier(self.item_lvl)
        scaled_base = round(self.base_max_dmg * base_multiplier)

        max_bonus, _ = get_bonus_damage(self)

        return scaled_base + bonus + max_bonus

    def calculate_item_xp_requirement(self):
        average_attack_cooldown = 1.0

        weapon_speed = self.attack_cooldown

        xp_requirement = 100 - ((weapon_speed - average_attack_cooldown) * 50)

        return round(xp_requirement)






