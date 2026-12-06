import random
from modules.affix_module import Affix

# "max_hp": 0, "st": 0, "df": 0, "mp": 0, "ev": 0, "cr": 0, "cd": 0, "hp_rr": 0, "hp_ra": 0

GREEN_AFFIXES = {
        "of_balance": Affix(
            name="of Balance",
            affix_type="suffix",
            affix_stats={"max_hp": 5, "st": 5, "df": 5},
            ac=random.choice([0, 1]),
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "of_minor_constitution": Affix(
            name="of Minor Constitution",
            affix_type="suffix",
            affix_stats={"max_hp": 15},
            ac=random.choice([0, 1]),
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "of_perseverance": Affix(
            name="of Perseverance",
            affix_type="suffix",
            affix_stats={"max_hp": 9, "df": 7},
            ac=random.choice([0, 1]),
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "of_the_rotund_fool": Affix(
            name="of the Rotund Fool",
            affix_type="suffix",
            affix_stats={"max_hp": 20, "st": -10},
            ac=1,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "of_big_critties": Affix(
            name="of Big Critties",
            affix_type="suffix",
            affix_stats={"cr": 3, "cd": 10},
            ac=1,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "of_thickness": Affix(
            name="of Thickness",
            affix_type="suffix",
            affix_stats={"max_hp": 5},
            ac=3,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["armor"],
            rarity="green"
        ),
        "of_grizzly_hands": Affix(
            name="of Grizzly Hands",
            affix_type="suffix",
            affix_stats={"max_hp": 10, "st": 3},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon"],
            rarity="green"
        ),
        "sharp": Affix(
            name="Sharp",
            affix_type="prefix",
            affix_stats={"st": 1},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon"],
            rarity="green"
        ),
        "agile": Affix(
            name="Agile",
            affix_type="prefix",
            affix_stats={"ev": 2},
            ac=random.choice([0, 1]),
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "genius's": Affix(
            name="Genius's",
            affix_type="prefix",
            affix_stats={"mp": 5},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "slippery": Affix(
            name="Slippery",
            affix_type="prefix",
            affix_stats={"ev": 3},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        ),
        "meatwall's": Affix(
            name="Meatwall's",
            affix_type="prefix",
            affix_stats={"max_hp": 25},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["armor"],
            rarity="green"
        ),
        "troll's": Affix(
            name="Troll's",
            affix_type="prefix",
            affix_stats={"hp_rr": 0.5, "hp_ra": 3},
            ac=0,
            min_dmg=random.choice([0, 1, 2]),
            max_dmg=random.choice([1, 2, 3]),
            item_type=["weapon", "armor"],
            rarity="green"
        )
    }

BLUE_AFFIXES = {
    "sir_lloyd's": Affix(
            name="Sir Lloyd's",
            affix_type="prefix",
            affix_stats={"st": 15},
            ac=0,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    ),
    "the_dead_queen's": Affix(
            name="The Dead Queen's",
            affix_type="prefix",
            affix_stats={"max_hp": 25, "st": 7, "df": 4},
            ac=0,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    ),
    "chosen_one's": Affix(
            name="Chosen One's",
            affix_type="prefix",
            affix_stats={"max_hp": 4, "st": 4, "df": 4, "mp": 4, "ev": 4},
            ac=0,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    ),
    "of_the_knight_council": Affix(
            name="of the Knight Council",
            affix_type="suffix",
            affix_stats={"df": 8},
            ac=6,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    ),
    "of_the_assassin_prince": Affix(
            name="of the Assassin Prince",
            affix_type="suffix",
            affix_stats={"st": 8, "ev": 6},
            ac=0,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    ),
    "of_the_children_of_scales": Affix(
            name="of the Children of Scales",
            affix_type="suffix",
            affix_stats={"max_hp": 55, "st": 4, "df": 5},
            ac=0,
            min_dmg=random.choice([3, 4, 5]),
            max_dmg=random.choice([4, 5, 6]),
            item_type=["weapon", "armor"],
            rarity="blue"
    )
}

YELLOW_AFFIXES = {
    "of_the_burning_moonlight": Affix(
            name="of the Burning Moonlight",
            affix_type="suffix",
            affix_stats={"max_hp": 200, "st": 26, "df": 15},
            ac=8,
            min_dmg=random.choice([8, 9, 10]),
            max_dmg=random.choice([9, 10, 11]),
            item_type=["weapon", "armor"],
            rarity="yellow"
        )}

PURPLE_AFFIXES = {
    "ancient_being's": Affix(
            name="Ancient Being's",
            affix_type="prefix",
            affix_stats={"max_hp": 350, "mp": 55, "ev": 5, "hp_rr": 2.0, "hp_ra": 15},
            ac=3,
            min_dmg=random.choice([23, 24, 25]),
            max_dmg=random.choice([24, 25, 26]),
            item_type=["weapon", "head"],
            rarity="purple"
        )}

ALL_AFFIXES = {
    **GREEN_AFFIXES,
    **BLUE_AFFIXES,
    **YELLOW_AFFIXES,
    **PURPLE_AFFIXES
}
