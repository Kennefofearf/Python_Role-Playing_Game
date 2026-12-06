import random

from systems.collision_system import collision_check, entity_collision_check
from data.maps.sw_island_rules import BLOCKED_CELLS
from systems.combat.abilities.movement import movement_bonus
from systems.combat.abilities.counter_abilities import dodge_result


class DamageEffect:

    def __init__(self, base_dmg, scaling_stat, scaling, dmg_type, bonus_func=None):
        self.base_dmg = base_dmg
        self.scaling_stat = scaling_stat
        self.scaling = scaling
        self.dmg_type = dmg_type
        self.bonus_func = bonus_func

    def apply(self, user, target, now):
        stat_value = getattr(user, self.scaling_stat, 0)

        total_dmg = self.base_dmg + (stat_value * self.scaling)

        if self.bonus_func is not None:
            total_dmg += self.bonus_func(self, user, now)

        total_dmg = round(total_dmg)

        if self.dmg_type == "blunt":
            total_dmg = max(0, total_dmg - target.df)

        target.take_dmg(total_dmg)

        return total_dmg


class CounterEffect:
    def __init__(self, effect_id, name):
        self.effect_id = effect_id
        self.name = name

    def apply(self, user, target, now):
        bonus_dmg, bonus_dmg_taken = dodge_result(self.effect_id, user, target, now)

        target_dmg_received = (random.randint((user.weapon.min_dmg + user.st),
                       (user.weapon.max_dmg + user.st))) - target.df * bonus_dmg
        user_dmg_received = (target.st - user.df) * bonus_dmg_taken

        target.take_dmg(target_dmg_received)
        user.take_dmg(user_dmg_received)

        return target_dmg_received, user_dmg_received



class ActiveDot:
    def __init__(self, effect_id, name, verb, damage, interval, duration, source, now):
        self.effect_id = effect_id
        self.name = name
        self.verb = verb
        self.damage = damage
        self.interval = interval
        self.expires_at = now + duration
        self.next_tick = now + interval
        self.source = source


class DotEffect:
    def __init__(self, effect_id, name, verb, damage, interval, duration):
        self.effect_id = effect_id
        self.name = name
        self.verb = verb
        self.damage = damage
        self.interval = interval
        self.duration = duration

    def apply(self, user, target, now):
        active_dot = ActiveDot(
            effect_id=self.effect_id,
            name=self.name,
            verb=self.verb,
            damage=self.damage,
            interval=self.interval,
            duration=self.duration,
            source=user,
            now=now
        )

        target.active_effects.append(active_dot)

        return active_dot


class ActiveStun:
    def __init__(self, effect_id, name, duration, source, now):
        self.effect_id = effect_id
        self.name = name
        self.expires_at = now + duration
        self.source = source


class StunEffect:
    def __init__(self, effect_id, name, duration):
        self.effect_id = effect_id
        self.name = name
        self.duration = duration

    def apply(self, user, target, now):
        active_stun = ActiveStun(
            effect_id=self.effect_id,
            name=self.name,
            duration=self.duration,
            source=user,
            now=now
        )

        target.active_effects.append(active_stun)

        return active_stun


class MovementEffect:
    def __init__(self, effect_id, name, verb):
        self.effect_id = effect_id
        self.name = name
        self.verb = verb

    def apply(self, user, target, now, game_map, enemies):
        dy, dx = movement_bonus(self.effect_id, user, target)

        next_y, next_x = user.future_position(dy, dx)

        dy, dx = collision_check(game_map, BLOCKED_CELLS, dy, dx, next_y, next_x)

        if (dy, dx) == (0, 0):
            return False

        next_y, next_x = user.future_position(dy, dx)

        for enemy in enemies:
            if enemy.alive and enemy is not user:
                if entity_collision_check(enemy, next_y, next_x):
                    return False

        user.move(dy, dx)

        return True