import curses
import time
import os

from pathlib import Path
from UI.title_screen import title_screen
from systems.combat.ability_logic import use_ability, update_active_effects, update_cooldowns
from curses import wrapper
from systems.combat.combat import player_auto_attack_logic, enemy_auto_attack_logic, enemy_death_handler
from UI.inventory_screen import open_inventory_window
from UI.enemy_window import draw_enemy_window, create_enemy_window
from UI.character_sheet import draw_character_sheet, create_character_sheet
from UI.player_window import create_gear_progress_window, draw_gear_progress_window
from UI.xp_bar import draw_xp_bar, create_xp_bar
from systems.player_persistence.character_creator import create_player_character
from UI.character_select_screen import character_select_screen
from systems.player_persistence.load_character import load_character
from systems.player_persistence.json_to_player import json_to_player
from systems.player_persistence.get_saved_characters import get_saved_characters
from UI.colors import init_colors, RED_BG, RED, BLUE, GREEN, YELLOW, CYAN, MAGENTA
from UI.combat_log import create_combat_log_windows, draw_log, handle_scroll_log
from UI.action_bar import create_action_bar, draw_action_bar
from UI.create_game_windows import create_game_windows
from UI.map_editor import map_editor
from UI.visual_effects import update_visual_effects, get_entity_color
from modules.player_module import Player
from modules.camera_module import calculate_viewport, Camera
from systems.player_persistence.save_character import player_to_dict
from systems.player_persistence.player_to_json import player_dict_to_json
from systems.maps.map_system import display_xp_map
from systems.collision_system import collision_check, entity_collision_check
from data.maps.sw_island_rules import ENEMY_TYPES, get_enemy_spawns, gem_pickup_locations, \
    BLOCKED_CELLS
from data.stat_pickups import STAT_PICKUPS
from systems.convert_xp_file import load_xp

BASE_DIR = Path(__file__).resolve().parent
MAP_DIR = BASE_DIR / "maps"

filename = "SW_Island.xp"

enemies = []
gems = []

ABILITY_KEYS = {ord("1"): "1", ord("2"): "2", ord("3"): "3", ord("4"): "4"}

MIN_HEIGHT = 50
MIN_WIDTH = 160

DEFAULT_HEIGHT = 80
DEFAULT_WIDTH = 180

os.system(f"mode con: cols={DEFAULT_WIDTH} lines={DEFAULT_HEIGHT}")


def check_terminal_size(stdscr, min_h, min_w):
    while True:
        screen_h, screen_w = stdscr.getmaxyx()

        if screen_h >= min_h and screen_w >= min_w:
            stdscr.clear()
            return

        stdscr.erase()

        messages = [
            "Terminal window is too small!",
            f"Required: {min_w} x {min_h}",
            f"Current: {screen_w} x {screen_h}",
            "Reduce your font size or maximize the window."
        ]

        for row, message in enumerate(messages):
            if row < screen_h and screen_w > 1:
                stdscr.addnstr(row, 0, message, screen_w - 1)

        stdscr.refresh()
        curses.napms(200)


def reset_enemies():
    enemies.clear()

    for enemy_type, y, x, radius, aggro_range in get_enemy_spawns():
        enemy = ENEMY_TYPES[enemy_type]()
        enemy.position = [y, x]
        enemy.home_position = [y, x]
        enemy.move_radius = radius
        enemy.aggro_range = aggro_range
        enemies.append(enemy)


def spawn_gems(player):
    gems.clear()

    for gem_name, y, x in gem_pickup_locations():
        gem = STAT_PICKUPS[gem_name]()
        gem.id = gem_name
        if gem.id not in player.collected_gems:
            gem.position = [y, x]
            gems.append(gem)
        else:
            continue

def mouse_actions(mx, my, bstate, player):
    if bstate & curses.BUTTON1_CLICKED:
        for enemy in enemies:
            if (my, mx) == tuple(enemy.position) and enemy.alive:
                player.target = enemy
                return True, enemy
        return True, None
    return False, None


def draw_gems(stdscr, gems, player, camera, start_y, start_x):
    for gem in gems:

        screen_y, screen_x = camera.world_to_screen(gem.position[0], gem.position[1], start_y, start_x)

        if not (start_y <= screen_y < start_y + camera.height and start_x <= screen_x < start_x + camera.width):
            continue

        if gem.st > 0:
            color = RED
        elif gem.df > 0:
            color = BLUE
        elif gem.hp > 0:
            color = GREEN
        elif gem.ev > 0:
            color = YELLOW
        elif gem.hra > 0:
            color = CYAN
        else:
            color = MAGENTA


        stdscr.addch(screen_y, screen_x, gem.icon, curses.color_pair(color))


def draw_enemies(stdscr, enemies, selected, prev_positions, camera, start_y, start_x):
    for enemy in enemies:
        if not enemy.alive:
            continue

        screen_y, screen_x = camera.world_to_screen(enemy.position[0], enemy.position[1], start_y, start_x)

        if not (start_y <= screen_y < start_y + camera.height and start_x <= screen_x < start_x + camera.width):
            continue

        if enemy == selected:
            attr = curses.color_pair(1)
        else:
            attr = curses.A_NORMAL

        attr = get_entity_color(enemy, attr)

        stdscr.addch(screen_y, screen_x, enemy.icon, attr)
        prev_positions.append((screen_y, screen_x))


def world_event_logic(player, py, px, stdscr, combat_messages, inner, scroll_offset, enemy_window, game_map, start_y,
                      start_x, camera):
    now = time.time()

    win_y, win_x = enemy_window.getbegyx()
    win_h, win_w = enemy_window.getmaxyx()

    player.regenerate_hp(now)
    update_cooldowns(player, now)
    update_active_effects(player, now, combat_messages)
    ny, nx = player.future_position(py, px)
    py, px = collision_check(game_map, BLOCKED_CELLS, py, px, ny, nx)
    ny, nx = player.future_position(py, px)

    player_hit = player_auto_attack_logic(player, add_log_messages, combat_messages)
    enemy_hit = enemy_auto_attack_logic(enemies, player, add_log_messages, combat_messages)

    if player_hit or enemy_hit:
        draw_log(inner, combat_messages, scroll_offset)

    if player.player_death:
        add_log_messages(combat_messages, [(f"RIP...", 1)])
        draw_log(inner, combat_messages, scroll_offset)
        screen_y, screen_x = camera.world_to_screen(player.position[0], player.position[1], start_y, start_x)
        stdscr.addstr(screen_y, screen_x, player.icon, curses.color_pair(RED_BG))
        stdscr.refresh()
        time.sleep(3)
        return True

    for e in enemies:

        update_active_effects(e, now, combat_messages)

        if not e.alive and not e.death_processed:
            enemy_death_handler(player, e, add_log_messages, combat_messages)
            e.death_processed = True

        e.respawn_timer(player)

        if not e.alive:
            continue

        is_stunned = any(effect.effect_id == "stun" for effect in e.active_effects)

        if is_stunned:
            ey = 0
            ex = 0
        else:
            ey, ex = e.enemy_random_movement()
            ey, ex = e.aggro(player)

        ney, nex = e.future_position(ey, ex)
        ey, ex = collision_check(game_map, BLOCKED_CELLS, ey, ex, ney, nex)
        ney, nex = e.future_position(ey, ex)

        if entity_collision_check(player, ney, nex):
            ey, ex = 0, 0

        if not e.movement_range(ey, ex) and not e.is_aggroed:
            ey, ex = 0, 0

        ney, nex = e.future_position(ey, ex)

        if entity_collision_check(e, ny, nx):
            py, px = 0, 0

        elif (ny, nx) == (ney, nex):
            py = 0
            px = 0


        ny, nx = player.future_position(py, px)

        e.move(ey, ex)

    for gem in gems:
        if player.position == gem.position:
            player.base_st += gem.st
            player.base_df += gem.df
            player.base_max_hp += gem.hp
            player.base_evasion += gem.ev
            player.base_hp_ra += gem.hra

            player.collected_gems.append(gem.id)
            gem.gem_log_message(add_log_messages, combat_messages)
            gems.remove(gem)


    player.move(py, px)

    return False


def movement_area(win, y, x):
    h, w = win.getmaxyx()
    return 1 <= y <= h - 2 and 1 <= x <= w - 2


def inside_map(game_map, y, x):
    return (
        0 <= y < len(game_map) and 0 <= x < len(game_map[y])
    )


def add_log_messages(combat_messages, message_pair):
    if len(combat_messages) > 200:
        combat_messages.pop(0)

    combat_messages.append(message_pair)


def gamestart(stdscr, player):
    curses.cbreak()
    init_colors()

    curses.noecho()
    curses.curs_set(0)
    stdscr.keypad(True)
    curses.mousemask(curses.ALL_MOUSE_EVENTS | curses.REPORT_MOUSE_POSITION)
    curses.mouseinterval(200)
    stdscr.timeout(17)
    selected = None

    stdscr.clear()

    game_map = load_xp(MAP_DIR / filename)
    color_ids = {}
    pair_ids = {}

    player.position = [75, 21]

    # Window rendering
    check_terminal_size(stdscr, 50, 160)

    stdscr.border(ord("#"), ord("#"), ord("#"), ord("#"), ord("O"), ord("O"), ord("O"), ord("O"))
    stdscr.refresh()

    gear_progress_window = create_gear_progress_window(stdscr)
    action_bar = create_action_bar(stdscr)
    xp_bar = create_xp_bar(stdscr)
    player.update_xp_bar()

    enemy_window = create_enemy_window(stdscr)
    character_sheet = create_character_sheet(stdscr)

    prev_positions = []

    outer, inner, outer_h, outer_w = create_combat_log_windows(stdscr)
    combat_messages = []
    log_height = inner.getmaxyx()[0]
    scroll_offset = 0
    window_too_small = False

    last_y, last_x = stdscr.getmaxyx()

    start_y, start_x, world_height, world_width = calculate_viewport(last_y, last_x)

    camera = Camera(world_height, world_width)

    render_cache = {}

    last_view = None
    redraw_map = True

    draw_ms = 0.0
    refresh_ms = 0.0

    while True:
        update_visual_effects()
        y_max, x_max = stdscr.getmaxyx()

        if y_max < MIN_HEIGHT or x_max < MIN_WIDTH:
            window_too_small = True

            stdscr.clear()
            stdscr.addstr(0, 0, "Expand window to continue")
            stdscr.refresh()
            stdscr.getch()
            continue

        if (y_max, x_max) != (last_y, last_x) or window_too_small:
            (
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
            ) = create_game_windows(stdscr, player)

            last_y, last_x = y_max, x_max

            start_, start_x, camera.height, camera.width = calculate_viewport(last_y, last_x)

            prev_positions.clear()
            last_view = None
            redraw_map = True
            window_too_small = False

        camera.follow(player.position[0], player.position[1], len(game_map), len(game_map[0]))

        current_view = (camera.y, camera.x, camera.height, camera.width, start_y, start_x)

        if redraw_map or current_view != last_view:
            draw_start = time.perf_counter()
            display_xp_map(stdscr, game_map, start_y, start_x, color_ids, pair_ids, render_cache, camera)
            draw_ms = (time.perf_counter() - draw_start) * 1000

        else:
            for screen_y, screen_x in prev_positions:
                map_y = screen_y - start_y + camera.y
                map_x = screen_x - start_x + camera.x

                if (
                        start_y <= screen_y < start_y + camera.height
                        and start_x <= screen_x < start_x + camera.width
                        and 0 <= map_y < len(game_map) and 0 <= map_x < len(game_map[map_y])
                ):
                    cell = game_map[map_y][map_x]
                    char, color = render_cache[cell]
                    stdscr.addstr(screen_y, screen_x, char, color)

        prev_positions = []
        last_view = current_view
        redraw_map = False

        draw_gear_progress_window(gear_progress_window, player, draw_ms, refresh_ms)
        draw_action_bar(action_bar, player)
        draw_xp_bar(xp_bar, player)

        draw_character_sheet(character_sheet, player)
        draw_enemy_window(enemy_window, selected, player)

        player.player_spawn(stdscr, prev_positions, camera, start_y, start_x)
        draw_enemies(stdscr, enemies, selected, prev_positions, camera, start_y, start_x)
        draw_gems(stdscr, gems, player, camera, start_y, start_x)

        refresh_start = time.perf_counter()
        stdscr.refresh()
        refresh_ms = (time.perf_counter() - refresh_start) * 1000

        key = stdscr.getch()

        if key in (ord("w"), ord("a"), ord("s"), ord("d")):
            curses.flushinp()

        if key == ord("q"):

            data = player_to_dict(player)
            player_dict_to_json(data)

            break

        # elif key == ord("e"):
        #     stdscr.clear()
        #     map_editor(stdscr, map_1)

        elif key == ord("i"):
            open_inventory_window(stdscr, player)
            stdscr.touchwin()
            redraw_map = True

        # elif key == ord("c"):
        #     player_window.clear()
        #     show_character_sheet(stdscr, player)
        #     redraw_map = True

        # elif key == curses.KEY_RESIZE:
        #     create_game_windows(stdscr)

        elif key == curses.KEY_MOUSE:
            _, mx, my, _, bstate, = curses.getmouse()

            if start_y <= my < start_y + camera.height and start_x <= mx < start_x + camera.width:
                map_y = my - start_y + camera.y
                map_x = mx - start_x + camera.x

                clicked, picked = mouse_actions(map_x, map_y, bstate, player)
                selected = picked
                player.target = picked

            scroll_offset = handle_scroll_log(inner, mx, my, bstate, scroll_offset, combat_messages, log_height)

        if key in ABILITY_KEYS:
            slot = ABILITY_KEYS[key]
            ability_id = player.ability_slots[slot]

            if ability_id:
                success, message = use_ability(player, player.target, ability_id, time.time(), game_map, enemies,
                                               combat_messages)

                if not success:
                    add_log_messages(combat_messages, [(message, 0)])

        draw_log(inner, combat_messages, scroll_offset)

        py, px = player.input_action(key)

        player_died = world_event_logic(player, py, px, stdscr, combat_messages, inner, scroll_offset, enemy_window,
                                        game_map, start_y, start_x, camera)

        if player_died:
            return

        if selected and not selected.alive:
            selected = None

        stdscr.refresh()


def main(stdscr):
    while True:
        saved_characters = get_saved_characters()
        choice = title_screen(stdscr, saved_characters)

        if choice == "new_game":
            player_name = create_player_character(stdscr)
            player = Player(player_name)
            reset_enemies()
            spawn_gems(player)
            gamestart(stdscr, player)

        elif choice == "continue":
            name = character_select_screen(stdscr, saved_characters)
            data = load_character(name)
            player = json_to_player(data)
            reset_enemies()
            spawn_gems(player)
            gamestart(stdscr, player)

        # elif choice == "map_editor":
        #     game_map = load_xp(filename)
        #     map_editor(stdscr, game_map)

        elif choice == "quit":
            return


wrapper(main)


