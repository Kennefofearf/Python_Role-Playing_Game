import curses

from UI.colors import get_rarity_color
from data.weapon import Weapon


def create_character_sheet(stdscr):
    screen_y, screen_x = stdscr.getmaxyx()

    sheet_height = screen_y - 11
    sheet_width = 40

    start_y = 0
    start_x = 0

    character_sheet_window = curses.newwin(sheet_height, sheet_width, start_y, start_x)

    return character_sheet_window


def draw_character_sheet(character_sheet_window, player):
    sheet_y, sheet_x = character_sheet_window.getmaxyx()

    character_sheet_window.erase()
    character_sheet_window.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))

    if player.weapon:
        min_dmg = player.weapon.min_dmg + player.st
        max_dmg = player.weapon.max_dmg + player.st
    else:
        min_dmg = player.st
        max_dmg = player.st

    character_sheet_window.addstr(1, (sheet_x - len(player.name)) // 2, f"{player.name} Lvl: {player.lvl}")

    stats = [
        f"DMG: {min_dmg} - {max_dmg}",
        f" HP: {player.hp} / {player.max_hp}",
        f"STR: {player.st}",
        f"DEF: {player.df}",
        f" AC: {player.ac}",
        f"MGP: {player.mp}",
        f"EVA: {player.evasion}",
        f"CRT: {player.crit_rate}",
        f"CRD: {player.crit_dmg}",
        f"HRR: {player.hp_rr}",
        f"HRA: {player.hp_ra}",
        f" XP: {player.total_req_xp - player.req_xp} / {player.total_req_xp}",
    ]

    equipment = [
        ("HEAD", player.head),
        ("CHEST", player.chest),
        ("FEET", player.feet),
        ("WEAPON", player.weapon)
    ]

    row = 3
    spacing = 2 if sheet_y >= 44 else 1

    for stat in stats:
        if row >= sheet_y - 1:
            break

        character_sheet_window.addnstr(row, 2, stat, sheet_x - 3)

        row += spacing

    row += 1

    if row < sheet_y - 1:
        character_sheet_window.addstr(
            row,
            (sheet_x - len("EQUIPMENT")) // 2, "EQUIPMENT"
        )

    row += 1

    for slot, item in equipment:
        if item is None:
            continue

        if row + 2 >= sheet_y - 1:
            break

        color = get_rarity_color(item)

        character_sheet_window.addstr(row, 2, f"{slot}:")
        character_sheet_window.addnstr(row + 1, 2, item.display_name, sheet_x - 3, curses.color_pair(color))
        character_sheet_window.addstr(row + 2, 2, f"Lvl: {item.lvl} / {item.max_lvl}")

        row += 3 if spacing == 1 else 4

    # if player.head:
    #     color = get_rarity_color(player.head)
    #
    #     character_sheet_window.addstr(28, 2, "HEAD: ")
    #     character_sheet_window.addstr(29, 2, f"{player.head.name}", curses.color_pair(color))
    #     character_sheet_window.addstr(30, 2, f"Lvl: {player.head.lvl} / {player.head.max_lvl}")
    #
    # if player.chest:
    #     color = get_rarity_color(player.chest)
    #
    #     character_sheet_window.addstr(32, 2, "CHEST: ")
    #     character_sheet_window.addstr(33, 2, f"{player.chest.name}", curses.color_pair(color))
    #     character_sheet_window.addstr(34, 2, f"Lvl: {player.chest.lvl} / {player.chest.max_lvl}")
    #
    # if player.feet:
    #     color = get_rarity_color(player.feet)
    #
    #     character_sheet_window.addstr(36, 2, "FEET: ")
    #     character_sheet_window.addstr(37, 2, f"{player.feet.name}", curses.color_pair(color))
    #     character_sheet_window.addstr(38, 2, f"Lvl: {player.feet.lvl} / {player.feet.max_lvl}")
    #
    # if player.weapon:
    #     color = get_rarity_color(player.weapon)
    #
    #     character_sheet_window.addstr(40, 2, "WEAPON: ")
    #     character_sheet_window.addstr(41, 2, f"{player.weapon.name}", curses.color_pair(color))
    #     character_sheet_window.addstr(42, 2, f"Lvl: {player.weapon.lvl} / {player.weapon.max_lvl}")

    character_sheet_window.refresh()
