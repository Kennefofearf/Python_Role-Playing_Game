# Python Role-Playing Game

![Title screen](images/title-screen.png)

## About

This is a terminal-based role-playing game developed with Python's `curses` library. Development started in January 2026 with a goal of committing at least once a day. After nearly 1 year, the game is ready for a full demo. Development is ongoing, so expect occasional bugs or crashes. More content will be added over time.

## Features

- Real-time auto-attack combat
- Scrolling combat log with a 200-message history
- Scaling UI (still buggy)
- Procedurally generated equipment
- Item rarity and affix systems
- Equipment leveling and branching equipment skill trees
- Active and passive abilities
- Critical hits, evasion, and defense
- Damage bonuses against enemy species
- Character saves and inventory

## Controls

Keyboard and mouse are currently required.

| Input                         | Action                                                                         |
|-------------------------------|--------------------------------------------------------------------------------|
| W, A, S, D                    | Move                                                                           |
| Q                             | Return to the previous menu; save and quit when outside menus                  |
| I                             | Open inventory                                                                 |
| Left click an enemy           | Target it; the target turns red. You must target an enemy before attacking it. |
| Left click an inventory item  | View its description; additional controls appear in that window.               |
| Right click an inventory item | Remove the item from your inventory.                                           |
| Left click a skill tree node  | View its details; additional controls appear there.                            |
| Press num 1-4 in node info    | Assign ability to the respective hotkey. (if applicable)                       |

## Interface

![Interface](images/interface.png)

1. Character Sheet
2. Equipped abilities with respective hotkeys
3. Target info window
4. Gameplay window
5. Combat Log
6. Gear progress window
7. XP bar

## Installation

Download the demo from the repository's **Releases** page when a build is available. Follow the instructions included with that release.

## Screenshots

### Gameplay and combat

![Gameplay](images/gameplay_new.png)

![Combat](images/combat_new.png)

### Inventory and progression

![Inventory](images/inventory_new.png)

![Abilities](images/abilities_new.png)

![Skill tree](images/skill-tree_new.png)

## Roadmap

1. Spells!
2. Dungeons!
3. Better balance!

## Known Issues

- Blessing of Health gives a little too much HP per skill point invested.
- Resizing the window may cause crashes or strange UI behavior. If you receive a message on startup saying the minimum size is not met, then please restart the game after resizing the Terminal.
