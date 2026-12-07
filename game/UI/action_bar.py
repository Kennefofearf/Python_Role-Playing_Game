import curses
import time
from data.weapons_abilities_data import COMMON_WEAPON_ABILITIES
from systems.combat.abilities.auras import AURA_ABILITIES
from UI.colors import UNAVAILABLE


def create_action_bar(stdscr):
    screen_y, screen_x = stdscr.getmaxyx()

    sheet_height = 49
    sheet_width = 40

    start_y = 0
    start_x = screen_x - sheet_width

    action_bar = curses.newwin(sheet_height, sheet_width, start_y, start_x)

    return action_bar


def draw_action_bar(action_bar, player):
    action_bar.erase()
    action_bar.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))

    h, w = action_bar.getmaxyx()
    row = 3
    col = 2

    for slot, ability_id in player.ability_slots.items():

        action_bar.addstr(1, (w - len("Equipped Abilities")) // 2, "Equipped Abilities")

        if ability_id in AURA_ABILITIES:
            name = AURA_ABILITIES[ability_id]

            if not player.has_equipped_ability(ability_id):
                action_bar.addstr(row, col, f"{slot}: {name}", curses.color_pair(UNAVAILABLE))

            else:
                action_bar.addstr(row, col, f"{slot}: {name}")

        elif ability_id is not None:
            ability = COMMON_WEAPON_ABILITIES[ability_id]

            if not player.has_equipped_ability(ability_id):
                action_bar.addstr(1, col, f"{slot}: {ability.name}", curses.color_pair(UNAVAILABLE))
            else:
                cooldown_end = player.cooldowns.get(ability_id, 0)
                remaining = cooldown_end - time.time()

                if remaining > 0:
                    action_bar.addstr(row, col, f"{slot}: {remaining:.1f}")

                else:
                    action_bar.addstr(row, col, f"{slot}: {ability.name}")
        else:
            action_bar.addstr(row, col, f"{slot}: None")

        row += 5

    action_bar.refresh()
