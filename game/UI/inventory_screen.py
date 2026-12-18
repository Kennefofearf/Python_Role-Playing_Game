import curses
import textwrap
import re
import json
from data.skill_node_data import STAT_NAMES
from data.weapon import Weapon
from data.affix_data import ALL_AFFIXES
from UI.colors import get_rarity_color
from UI.skill_tree_screen import open_skill_tree


# def dbg(data):
#     with open("debug.txt", "a") as f:
#         f.write(json.dumps(data, indent=4))
#         f.write("\n\n")


def add_wrapped_text(window, row, x, text, max_width, color=None):
    height, width = window.getmaxyx()

    wrapped_lines = textwrap.wrap(str(text), max_width, break_long_words=True, break_on_hyphens=True)

    for line in wrapped_lines:
        if row >= height - 1:
            break

        if color:
            window.addstr(row, x, line, color)
        else:
            window.addstr(row, x, line)

        row += 1

    return row


def get_item_stat_bonus(item, stat):
    if not item:
        return 0

    total = item.base_stats.get(stat, 0)

    for affix_id in item.affixes:
        affix_data = ALL_AFFIXES[affix_id]
        total += affix_data.affix_stats.get(stat, 0)

    total += item.skill_tree_bonus(item, stat)

    return total


def open_inventory_window(stdscr, player):
    curses.mousemask(curses.ALL_MOUSE_EVENTS | curses.REPORT_MOUSE_POSITION)

    selected_item = None
    drop_item = False
    item_description_window = None

    while True:
        stdscr_y, stdscr_x = stdscr.getmaxyx()
        height = int(stdscr_y * 0.7)
        inventory_width = int(stdscr_x * 0.35)
        description_width = int(stdscr_x * 0.35)
        start_y = int(stdscr_y * 0.15)
        inventory_x = int(stdscr_x * 0.10)
        description_x = int(stdscr_x * 0.55)

        inventory_window = curses.newwin(height, inventory_width, start_y, inventory_x)
        inventory_window.box()
        inventory = player.inventory

        inventory_window.addstr(1, (int(inventory_width / 2) - 11), f"Inventory ({len(inventory)})")

        item_rows = {}

        row = 3

        for item in inventory:

            display_name = item.display_name

            if item == player.weapon:
                display_name = "* " + display_name
            elif item.type == "armor":
                if item == getattr(player, item.slot):
                    display_name = "* " + display_name

            item_color = get_rarity_color(item)

            item_start_row = row

            row = add_wrapped_text(inventory_window, row, 2, display_name, inventory_width - 4,
                                   curses.color_pair(item_color))

            for clickable_row in range(item_start_row, row):

                item_rows[start_y + clickable_row] = item

        if selected_item:

            lvl = selected_item.lvl
            max_lvl = selected_item.max_lvl
            xp = selected_item.xp
            max_xp = selected_item.max_xp
            skill_points = selected_item.skill_points

            progress = xp / max_xp if max_xp > 0 else 0
            filled = int(progress * 10)

            new_item = selected_item

            if selected_item.type == "weapon":
                old_item = player.weapon
            elif selected_item.type == "armor":
                old_item = getattr(player, selected_item.slot)

            stat_forecast_hp = (
                    player.max_hp - get_item_stat_bonus(old_item, "max_hp")
                    + get_item_stat_bonus(new_item, "max_hp")
            )
            stat_forecast_st = (
                    player.st - get_item_stat_bonus(old_item, "st")
                    + get_item_stat_bonus(new_item, "st")
            )
            stat_forecast_df = (
                    player.df - get_item_stat_bonus(old_item, "df")
                    + get_item_stat_bonus(new_item, "df")
            )

            item_color = get_rarity_color(selected_item)
            item_description_window = curses.newwin(height, description_width, start_y, description_x)
            item_description_window.box()

            detail_x = description_width // 9
            max_width = description_width - detail_x - 2

            row = 1

            row = add_wrapped_text(item_description_window, row, detail_x, selected_item.display_name, max_width,
                                   curses.color_pair(item_color))

            row += 1
            item_description_window.addstr(row, detail_x, f"Lvl: {lvl} / {max_lvl}")
            row += 1

            item_description_window.addstr(row, detail_x, f"XP: {xp} / {max_xp}")
            row += 1

            item_description_window.addstr(row, detail_x, f"Skill Points: {skill_points}")
            row += 2

            if selected_item.type == "weapon":
                min_dmg = selected_item.min_dmg
                max_dmg = selected_item.max_dmg
            elif selected_item.type == "armor":
                ac = selected_item.ac

            if selected_item.type == "weapon":
                item_description_window.addstr(row, detail_x, f"DMG: {min_dmg} - {max_dmg}")
            elif selected_item.type == "armor":
                item_description_window.addstr(row, detail_x, f"AC: {ac}")
            row += 1

            stat_order = ["max_hp", "st", "df", "mp", "ev", "cr", "cd", "hp_rr", "hp_ra"]

            stats_listed = stat_order.copy()

            for affix_id in selected_item.affixes:
                affix_data = ALL_AFFIXES[affix_id]

                for stat in affix_data.affix_stats:
                    if stat not in stats_listed:
                        stats_listed.append(stat)

            tree_stats = Weapon.skill_tree_stats(selected_item)

            for stat in tree_stats:
                if stat not in stats_listed:
                    stats_listed.append(stat)

            stats_listed.sort(key=lambda stat: stat_order.index(stat))

            for stat in stats_listed:
                base_total = Weapon.affix_base_total(selected_item, stat)
                tree_bonus = Weapon.skill_tree_bonus(selected_item, stat)
                stat_display_name = STAT_NAMES[stat]
                if base_total != 0:
                    stat_text = f"{stat_display_name}: {base_total}"
                else:
                    stat_text = f"{stat_display_name}:"

                item_description_window.addstr(row, detail_x, stat_text)

                if tree_bonus > 0:
                    item_description_window.addstr(row, detail_x + len(stat_text), f" +{tree_bonus}",
                                                   curses.color_pair(3))
                elif tree_bonus < 0:
                    item_description_window.addstr(row, detail_x + len(stat_text), f" {tree_bonus}",
                                                   curses.color_pair(1))
                elif stat == "hp_rr" and tree_bonus < 0:
                    item_description_window.addstr(row, detail_x + len(stat_text),
                                                   f" {tree_bonus:.2f}".rstrip("0").rstrip("."),
                                                   curses.color_pair(3))
                row += 1

            row += 1

            item_description_window.addstr(row, detail_x,
                                               f" HP: {player.max_hp} --> {stat_forecast_hp}")
            row += 1
            item_description_window.addstr(row, detail_x,
                                               f"STR: {player.st} --> {stat_forecast_st}")
            row += 1
            item_description_window.addstr(row, detail_x,
                                               f"DEF: {player.df} --> {stat_forecast_df}")

            row += 3
            item_description_window.addstr(row, detail_x, f"(E)quip | (R)emove | S(k)ill Tree")

            if key == ord("e"):
                if selected_item.type == "weapon":
                    player.weapon = selected_item
                elif selected_item.type == "armor":
                    setattr(player, selected_item.slot, selected_item)
                item_description_window.erase()
                item_description_window.refresh()
                selected_item = None
                continue
            elif key == ord("r"):
                item_description_window.erase()
                item_description_window.refresh()
                if selected_item.type == "weapon":
                    if player.weapon == selected_item:
                        player.weapon = None
                elif selected_item.type == "armor":
                    if getattr(player, selected_item.slot) == selected_item:
                        setattr(player, selected_item.slot, None)

                selected_item = None
                continue
            elif key == ord("k"):
                item_description_window.erase()
                item_description_window.refresh()
                open_skill_tree(stdscr, selected_item, player)

            item_description_window.refresh()

        inventory_window.refresh()
        key = stdscr.getch()

        if key in (ord("q"), 27):
            if item_description_window:
                item_description_window.erase()
                item_description_window.refresh()
            inventory_window.clear()
            inventory_window.refresh()
            break

        if key == curses.KEY_RESIZE:
            curses.resize_term(0, 0)
            stdscr.clear()
            continue

        if key == curses.KEY_MOUSE:
            _, mouse_x, mouse_y, _, button_state = curses.getmouse()

            if button_state & curses.BUTTON1_CLICKED:
                if mouse_y in item_rows:
                    selected_item = item_rows[mouse_y]

            if button_state & curses.BUTTON3_CLICKED:
                if mouse_y in item_rows:
                    drop_item = item_rows[mouse_y]
                    if player.weapon == drop_item:
                        player.weapon = None
                    inventory.remove(drop_item)
