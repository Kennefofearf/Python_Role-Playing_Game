import curses
import time

from UI.colors import RED, YELLOW
from modules.player_module import Player


def create_enemy_window(stdscr):
    screen_h, screen_w = stdscr.getmaxyx()

    win_h, win_w = 7, 72

    start_y, start_x = 0, (screen_w - win_w) // 2
    target_window = curses.newwin(win_h, win_w, start_y, start_x)

    target_window.erase()
    target_window.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))

    target_window.refresh()

    return target_window


def draw_enemy_window(enemy_window, selected, player):
    enemy_window.erase()
    enemy_window.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))

    win_h, win_w = enemy_window.getmaxyx()

    if selected and selected.alive:
        selected_name = f"{selected.name} [{selected.lvl}]"
        enemy_window.addstr(1, win_w // 2 - (len(selected_name) // 2), f"{selected_name}")

        hp_percent = selected.hp / selected.max_hp
        bar_width = win_w - 16
        filled = int(hp_percent * bar_width)

        hp_bar = "#" * filled + "-" * (bar_width - filled)

        hp_display = f"{selected.hp} / {selected.max_hp}"

        enemy_window.addstr(3, win_w // 2 - (len(hp_bar) // 2), f"[{hp_bar}]", curses.color_pair(RED))
        enemy_window.addstr(3, win_w // 2 - (len(hp_display) // 2), hp_display)
        enemy_window.addstr(4, win_w // 6, f"STR: {selected.st}")
        enemy_window.addstr(4, win_w - (win_w // 3), f"DEF: {selected.df}")
        if player.has_equipped_ability("future sight"):
            now = time.time()
            cooldown_end = selected.last_attack_time + selected.attack_cooldown
            remaining = cooldown_end - now
            if remaining > 0:
                bar_width = 60
                progress = remaining / selected.attack_cooldown
                cooldown_bar_count = int(progress * bar_width)
                cooldown_bar_count = max(0, min(bar_width, cooldown_bar_count))

                cooldown_bar_text = '=' * cooldown_bar_count

                enemy_window.addstr(5, 6, f"{cooldown_bar_text:<20}", curses.color_pair(YELLOW))

        enemy_window.refresh()
    else:
        enemy_window.erase()
        enemy_window.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))
        enemy_window.refresh()
