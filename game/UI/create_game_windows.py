from UI.enemy_window import create_enemy_window
from UI.character_sheet import create_character_sheet
from UI.combat_log import create_combat_log_windows
from UI.player_window import create_gear_progress_window
from UI.action_bar import create_action_bar
from UI.xp_bar import create_xp_bar


def create_game_windows(stdscr, player):
    stdscr.clear()

    enemy_window = create_enemy_window(stdscr)
    character_sheet = create_character_sheet(stdscr, player)
    xp_bar = create_xp_bar(stdscr, player)
    outer, inner, outer_h, outer_w = create_combat_log_windows(stdscr)
    #player_window = create_player_window(stdscr)
    gear_progress_window = create_gear_progress_window(stdscr)
    action_bar = create_action_bar(stdscr)

    log_height = inner.getmaxyx()[0]

    stdscr.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))

    return (
        enemy_window,
        character_sheet,
        xp_bar,
        outer,
        inner,
        outer_h,
        outer_w,
        gear_progress_window,
        action_bar,
        log_height
    )
