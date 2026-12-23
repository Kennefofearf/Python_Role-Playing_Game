import curses
from UI.colors import init_colors, MAGENTA


def create_xp_bar(stdscr):
    screen_h, screen_w = stdscr.getmaxyx()

    bar_y = 3
    bar_x = screen_w - 78

    start_y = screen_h - 14
    start_x = 39

    xp_bar = curses.newwin(bar_y, bar_x, start_y, start_x)

    return xp_bar


def draw_xp_bar(xp_bar, player):

    xp_bar.erase()
    xp_bar.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))
    xp_bar.refresh()

    h, w = xp_bar.getmaxyx()

    bar_width = w - 4

    progress = player.total_req_xp - player.req_xp
    bar_count = int((progress / player.total_req_xp) * bar_width)
    bar_count = max(0, min(bar_width, bar_count))

    self.xp_bar_text = '=' * bar_count

    xp_bar.addstr(1, 1, f"[")
    xp_bar.addstr(1, 2, f"{player.xp_bar_text}", curses.color_pair(MAGENTA))
    xp_bar.addstr(1, w - 2, f"]")

    xp_bar.refresh()
