import random
import curses

from systems.items.loot_generator import roll_item_drop
from systems.combat.abilities.xp_passives import get_bonus_xp
from systems.combat.abilities.auras import get_passive_bonus
from modules.item_module import Item
from UI.colors import get_rarity_color
import time


def is_adjacent(p1, p2):
    y1, x1 = p1
    y2, x2 = p2
    return abs(y1 - y2) + abs(x1 - x2) == 1


def enemy_death_handler(player, target, add_log_messages, combat_messages):
    player.xp_gain(target.xp, combat_messages)
    add_log_messages(combat_messages, [(f"{target.name} falls! Gained {target.xp} XP!", 2)])

    dropped_item = roll_item_drop(target)

    if dropped_item:
        if len(player.inventory) >= 20:
            add_log_messages(combat_messages, [(f"Inventory is full.", 1)])
        else:
            player.inventory.append(dropped_item)
            item_color = get_rarity_color(dropped_item)
            add_log_messages(combat_messages, [(f"Picked up: ", 0),
                                                (f"{dropped_item.display_name}", item_color)])
    if player.target is target:
        player.target = None


def player_auto_attack_logic(player, add_log_messages, combat_messages):
    equipment = [player.weapon, player.head, player.chest, player.feet]

    target = player.target

    cooldown_bonus = get_passive_bonus(player, "attack_cooldown")

    attack_cooldown = player.attack_cooldown * (1 + cooldown_bonus)

    if target is None:
        return

    if not target.alive:
        player.target = None
        return

    if is_adjacent(player.position, target.position):
        now = time.time()

        if now - player.last_attack_time >= attack_cooldown:

            if player.weapon:
                dmg = (random.randint((player.weapon.min_dmg + player.st),
                       (player.weapon.max_dmg + player.st))) - target.df
            else:
                dmg = player.st - target.df

            if player.weapon and player.weapon.has_node("parry") and player.parry_ready:
                dmg += 20
                player.parry_ready = False

            species_bonus = player.get_species_damage_bonus(target.species)
            dmg *= 1 + species_bonus

            procrastination_bonus = player.get_pro_dev_bonus()
            dmg *= 1 + procrastination_bonus

            crit_roll = random.randint(1, 100)
            is_crit = player.crit_rate >= crit_roll

            if is_crit:
                dmg *= 1 + (player.crit_dmg * 0.01)
                curses.flash()

            dmg = max(0, round(dmg))

            target.take_dmg(dmg)
            player.last_attack_time = now

            if (player.has_equipped_ability("berserk aura")
                and "berserk aura" in player.ability_slots.values()):
                player.take_dmg(1)

            if is_crit:
                add_log_messages(combat_messages, [("+++++", 0), (f"{player.name} ", 2), ("crits ", 0), (f"{target.name} ", 1),
                                                   (f"for ", 0), (f"{dmg}", 2), ("!!!", 0), ("+++++", 0)])
            else:
                add_log_messages(combat_messages, [(f"{target.name} ", 1), ("is hit for ", 0), (f"{dmg}", 2),
                                                   ("!", 0)])

            if player.weapon:
                amount = 3
                amount += get_bonus_xp(player)

                Item.gain_item_xp(player.weapon, amount)


def enemy_auto_attack_logic(enemies, player, add_log_messages, combat_messages):

    for enemy in enemies:
        if not enemy.alive:
            continue

        is_stunned = any(effect.effect_id == "stun" for effect in enemy.active_effects)

        if is_stunned:
            enemy.is_attacking = False
            continue

        if is_adjacent(enemy.position, player.position):
            enemy.is_attacking = True
            now = time.time()
            if now - enemy.last_attack_time >= enemy.attack_cooldown:

                evasion_roll = random.randint(1, 100)
                player_evasion_total = player.evasion + (player.ac // 5)
                player_def_total = player.df + player.ac

                if player_evasion_total >= evasion_roll:
                    player.parry_ready = True

                    if player.feet:
                        Item.gain_item_xp(player.feet, 10)

                    if player.head:
                        Item.gain_item_xp(player.head, 3)

                    add_log_messages(combat_messages,
                                     [(f"{player.name} ", 2), ("evades the attack!", 0)])
                    enemy.last_attack_time = now
                    continue

                dmg = enemy.st - player_def_total + round(player.ac // 2)

                if dmg <= 0:
                    dmg = 0

                player.take_dmg(max(0, dmg))

                amount = 3
                if player.chest:
                    amount += get_bonus_xp(player)

                    Item.gain_item_xp(player.chest, amount)

                if player.head:
                    amount += get_bonus_xp(player)

                    Item.gain_item_xp(player.head, amount)

                enemy.last_attack_time = now
                add_log_messages(combat_messages,
                                 [(f"{player.name} ", 2), ("is hit for ", 0), (f"{dmg}", 1), ("!", 0)])

        else:
            enemy.is_attacking = False
