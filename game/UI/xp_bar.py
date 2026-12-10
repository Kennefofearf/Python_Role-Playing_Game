import curses
from UI.colors import init_colors, MAGENTA


def create_xp_bar(stdscr):
    screen_h, screen_w = stdscr.getmaxyx()

    bar_y = 3
    bar_x = 72

    start_y = screen_h - 14
    start_x = (screen_w - bar_x) // 2

    xp_bar = curses.newwin(bar_y, bar_x, start_y, start_x)

    return xp_bar


def draw_xp_bar(xp_bar, player):

    xp_bar.erase()
    xp_bar.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))
    xp_bar.refresh()

    h, w = xp_bar.getmaxyx()
    col = 2

    xp_bar.addstr(1, 1, f"[")
    xp_bar.addstr(1, 2, f"{player.xp_bar_text}", curses.color_pair(MAGENTA))
    xp_bar.addstr(1, 70, f"]")

    xp_bar.refresh()