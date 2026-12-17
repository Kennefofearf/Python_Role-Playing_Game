import curses
import sys
import time

from UI.colors import RED_BG, CYAN

flash_until = 0.0


def screen_flash(duration=0.15):
    global flash_until

    if flash_until and time.monotonic() >= flash_until:
        sys.stdout.write("\033[?5h")
        sys.stdout.flush()

    flash_until = time.monotonic() + duration


def get_entity_color(entity, default_color):
    if time.monotonic() < getattr(entity, "perfect_dodge_flash_until", 0):
        return curses.color_pair(CYAN)

    if time.monotonic() < entity.damage_flash_until:
        return curses.color_pair(RED_BG)

    return default_color


def get_entity_color_perf_dodge(user):
    if time.monotonic() < 0.2:
        return curses.color_pair(CYAN)

    return curses.A_NORMAL


def update_visual_effects():
    global flash_until

    if flash_until and time.monotonic() >= flash_until:
        sys.stdout.write("\033[?51")
        sys.stdout.flush()

        flash_until = 0.0