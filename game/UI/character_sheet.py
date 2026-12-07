import curses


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

    character_sheet_window.addstr(1, (sheet_x - len(player.name)) // 2, f"{player.name} Lvl: {player.lvl}")
    character_sheet_window.addstr(3, 2, f" HP: {player.hp} / {player.max_hp}")
    character_sheet_window.addstr(5, 2, f"STR: {player.st}")
    character_sheet_window.addstr(7, 2, f"DEF: {player.df}")
    character_sheet_window.addstr(9, 2, f" AC: {player.ac}")
    character_sheet_window.addstr(11, 2, f"MGP: {player.mp}")
    character_sheet_window.addstr(13, 2, f"EVA: {player.evasion}")
    character_sheet_window.addstr(15, 2, f"CRT: {player.crit_rate}")
    character_sheet_window.addstr(17, 2, f"CRD: {player.crit_dmg}")
    character_sheet_window.addstr(19, 2, f"HRR: {player.hp_rr}")
    character_sheet_window.addstr(21, 2, f"HRA: {player.hp_ra}")
    character_sheet_window.addstr(23, 2, f" XP: {player.total_req_xp - player.req_xp} / {player.total_req_xp}")

    # character_sheet_window.addstr(14, (sheet_x - len("EQUIPMENT")) // 2, f"EQUIPMENT")
    # if player.head:
    #     character_sheet_window.addnstr(16, 1,
    #                                       f" Head: {player.head.name} | Lvl: {player.head.lvl} / {player.head.max_lvl}",
    #                                   sheet_x - 2
    #                                   )
    #
    # if player.chest:
    #     character_sheet_window.addnstr(17, 1,
    #                                       f"Chest: {player.chest.name} | Lvl: {player.chest.lvl} / {player.chest.max_lvl}",
    #                                    sheet_x - 2
    #                                    )
    #
    # if player.feet:
    #     character_sheet_window.addnstr(18, 1,
    #                                       f" Feet: {player.feet.name} | Lvl: {player.feet.lvl} / {player.feet.max_lvl}",
    #                                    sheet_x - 2
    #                                    )
    #
    # if player.weapon:
    #     character_sheet_window.addnstr(
    #             19, 1, f"  Wpn: {player.weapon.name} | Lvl: {player.weapon.lvl} / {player.weapon.max_lvl}",
    #     sheet_x - 2
    #     )

    character_sheet_window.refresh()
