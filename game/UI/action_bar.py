import curses
import time
from data.weapons_abilities_data import COMMON_WEAPON_ABILITIES
from systems.combat.abilities.auras import AURA_ABILITIES
from UI.colors import UNAVAILABLE, YELLOW


def create_action_bar(stdscr):
    screen_y, screen_x = stdscr.getmaxyx()

    sheet_height = screen_y - 14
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

    slot_count = len(player.ability_slots)
    available_rows = h - row - 1

    row_spacing = max(1, min(3, available_rows // max(1, slot_count)))

    action_bar.addstr(1, (w - len("Equipped Abilities")) // 2, "Equipped Abilities")

    for slot, ability_id in player.ability_slots.items():

        if row >= h - 1:
            break


        if ability_id in AURA_ABILITIES:
            name = AURA_ABILITIES[ability_id]

            if not player.has_equipped_ability(ability_id):
                action_bar.addstr(row, col, f"{slot}: {name}", curses.color_pair(UNAVAILABLE))

            else:
                action_bar.addstr(row, col, f"{slot}: {name}")


        elif ability_id is not None:
            ability = COMMON_WEAPON_ABILITIES[ability_id]

            if not player.has_equipped_ability(ability_id):
                action_bar.addstr(row, col, f"{slot}: {ability.name}", curses.color_pair(UNAVAILABLE))
            else:
                cooldown_end = player.cooldowns.get(ability_id, 0)
                remaining = cooldown_end - time.time()
                if remaining > 0:
                    bar_width = max(1, w - col - len(str(slot)) - len(str(int(remaining))) - 6)
                    progress = remaining / ability.cooldown
                    cooldown_bar_count = int(progress * bar_width)
                    cooldown_bar_count = max(0, min(bar_width, cooldown_bar_count))

                    cooldown_bar_text = '=' * cooldown_bar_count

                    action_bar.addstr(row, col, f"{slot}: ["
                                        f"{cooldown_bar_text:<{bar_width}}"
                                        f"] {int(remaining)}", curses.color_pair(YELLOW))

                else:
                    action_bar.addstr(row, col, f"{slot}: {ability.name}")
        else:
            action_bar.addstr(row, col, f"{slot}: None")

        row += row_spacing

    action_bar.refresh()
