import curses

from UI.colors import get_rarity_color
from data.weapon import Weapon


def create_character_sheet(stdscr):
    screen_y, screen_x = stdscr.getmaxyx()

    sheet_height = 49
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
    character_sheet_window.addstr(3, 2, f"DMG: {min_dmg} - {max_dmg}")
    character_sheet_window.addstr(5, 2, f" HP: {player.hp} / {player.max_hp}")
    character_sheet_window.addstr(7, 2, f"STR: {player.st}")
    character_sheet_window.addstr(9, 2, f"DEF: {player.df}")
    character_sheet_window.addstr(11, 2, f" AC: {player.ac}")
    character_sheet_window.addstr(13, 2, f"MGP: {player.mp}")
    character_sheet_window.addstr(15, 2, f"EVA: {player.evasion}")
    character_sheet_window.addstr(17, 2, f"CRT: {player.crit_rate}")
    character_sheet_window.addstr(19, 2, f"CRD: {player.crit_dmg}")
    character_sheet_window.addstr(21, 2, f"HRR: {player.hp_rr}")
    character_sheet_window.addstr(23, 2, f"HRA: {player.hp_ra}")
    character_sheet_window.addstr(25, 2, f" XP: {player.total_req_xp - player.req_xp} / {player.total_req_xp}")

    character_sheet_window.addstr(27, (sheet_x - len("EQUIPMENT")) // 2, f"EQUIPMENT")
    if player.head:
        color = get_rarity_color(player.head)

        character_sheet_window.addstr(28, 2, "HEAD: ")
        character_sheet_window.addstr(29, 2, f"{player.head.name}", curses.color_pair(color))
        character_sheet_window.addstr(30, 2, f"Lvl: {player.head.lvl} / {player.head.max_lvl}")

    if player.chest:
        color = get_rarity_color(player.chest)

        character_sheet_window.addstr(32, 2, "CHEST: ")
        character_sheet_window.addstr(33, 2, f"{player.chest.name}", curses.color_pair(color))
        character_sheet_window.addstr(34, 2, f"Lvl: {player.chest.lvl} / {player.chest.max_lvl}")

    if player.feet:
        color = get_rarity_color(player.feet)

        character_sheet_window.addstr(36, 2, "FEET: ")
        character_sheet_window.addstr(37, 2, f"{player.feet.name}", curses.color_pair(color))
        character_sheet_window.addstr(38, 2, f"Lvl: {player.feet.lvl} / {player.feet.max_lvl}")

    if player.weapon:
        color = get_rarity_color(player.weapon)

        character_sheet_window.addstr(40, 2, "WEAPON: ")
        character_sheet_window.addstr(41, 2, f"{player.weapon.name}", curses.color_pair(color))
        character_sheet_window.addstr(42, 2, f"Lvl: {player.weapon.lvl} / {player.weapon.max_lvl}")

    character_sheet_window.refresh()
