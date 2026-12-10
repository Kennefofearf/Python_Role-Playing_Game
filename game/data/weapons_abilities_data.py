from shutil import move

from modules.ability_module import Ability
from modules.effect_module import DamageEffect, DotEffect, StunEffect, MovementEffect, CounterEffect
from systems.combat.abilities.specialized_effects import combo_ender_bonus, all_or_nothing_bonus

COMMON_WEAPON_ABILITIES = {
    "gash": Ability(
        ability_id="gash",
        name="Gash",
        tooltip="Give the target a deep cut that bleeds 2 damage/1 secs for 5 seconds.",
        cooldown=16,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=18,
                scaling_stat="st",
                scaling=0.1,
                dmg_type=["physical", "slash"]
            ),
            DotEffect(
                effect_id="bleed",
                name="bleed_gash",
                verb=f"bleeds for",
                damage=6,
                interval=1.0,
                duration=5.0
            )
        ]
    ),
    "bash": Ability(
        ability_id="bash",
        name="Bash",
        tooltip="Hit the target with the hilt of your weapon for 10 damage.",
        cooldown=10,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=30,
                scaling_stat="st",
                scaling=0.1,
                dmg_type=["physical", "blunt"]
            )
        ]
    ),
    "quick hit": Ability(
        ability_id="quick hit",
        name="Quick Hit",
        tooltip="Hit the target quickly for 5 damage. Fast cooldown.",
        cooldown=3,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=15,
                scaling_stat="evasion",
                scaling=0.2,
                dmg_type=["physical"]
            )
        ]
    ),
    "head rattle": Ability(
        ability_id="head rattle",
        name="Head Rattle",
        tooltip="Hit the target on the head for 7 damage and stunning them for 2 seconds.",
        cooldown=20,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=7,
                scaling_stat="st",
                scaling=0.5,
                dmg_type=["physical", "blunt"]
            ),
            StunEffect(
                effect_id="stun",
                name="stun_head_rattle",
                duration=2
            )
        ]
    ),
    "vault": Ability(
        ability_id="vault",
        name="Vault",
        tooltip="Leap over the target, landing on their opposite side.",
        cooldown=30,
        range=1,
        target_type="enemy",
        effects=[
            MovementEffect(
                effect_id="movement_vault",
                name="vault",
                verb="vaults over "
            )
        ]
    ),
    "combo ender": Ability(
        ability_id="combo ender",
        name="combo_ender",
        tooltip="Attempt to end the target's life with a heavy blow. "
                        "Deals 20% more damage for each ability on cooldown.",
        cooldown=90,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=20,
                scaling_stat="st",
                scaling=0.5,
                dmg_type=["physical"],
                bonus_func=combo_ender_bonus
            )
        ]
    ),
    "perfect dodge": Ability(
        ability_id="perfect dodge",
        name="Perfect Dodge",
        tooltip="Attempt to dodge an attack at the last second. "
                        "Increases follow up damage based on how how close the ability was executed to the enemy's attack."
                        "Failure to dodge causes the enemy's next hit to do 100% more damage."
                        "(Follow up damage gets a +modifier from EVA.)",
        cooldown=120,
        range=1,
        target_type="enemy",
        effects=[
            CounterEffect(
                effect_id="perfect_dodge",
                name="Perfect Dodge",
            )
        ]
    ),
    "all or nothing": Ability(
        ability_id="all or nothing",
        name="All or Nothing",
        tooltip="Attack 50% faster but lose 1 hp per attack. Must be equipped on the action bar.",
        cooldown=600,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=1,
                scaling_stat="st",
                scaling=0,
                dmg_type=["physical"],
                bonus_func=all_or_nothing_bonus
            )
        ]
    ),
    "gash ii": Ability(
        ability_id="gash ii",
        name="Gash II",
        tooltip="Give the target a deep cut that bleeds 10 damage/1 secs for 10 seconds.",
        cooldown=16,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=35,
                scaling_stat="st",
                scaling=0.1,
                dmg_type=["physical", "slash"]
            ),
            DotEffect(
                effect_id="bleed",
                name="bleed_gash",
                verb=f"bleeds for",
                damage=10,
                interval=1.0,
                duration=10.0
            )
        ]
    ),
    "bash ii": Ability(
        ability_id="bash ii",
        name="Bash II",
        tooltip="Hit the target with the hilt of your weapon for 80 damage.",
        cooldown=10,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=80,
                scaling_stat="st",
                scaling=0.1,
                dmg_type=["physical", "blunt"]
            )
        ]
    ),
    "quick hit ii": Ability(
        ability_id="quick hit ii",
        name="Quick Hit II",
        tooltip="Hit the target quickly for 15 damage, 30% chance to not trigger its cooldown.",
        cooldown=3,
        range=1,
        target_type="enemy",
        effects=[
            DamageEffect(
                base_dmg=30,
                scaling_stat="evasion",
                scaling=0.2,
                dmg_type=["physical"]
            )
        ]
    ),
}
