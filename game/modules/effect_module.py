from systems.collision_system import collision_check, entity_collision_check
from data.maps.sw_island_rules import BLOCKED_CELLS


class DamageEffect:

    def __init__(self, effect_id, name, base_dmg, scaling_stat, scaling, dmg_type):
        self.base_dmg = base_dmg
        self.scaling_stat = scaling_stat
        self.scaling = scaling
        self.dmg_type = dmg_type

    def apply(self, user, target, now):
        stat_value = getattr(user, self.scaling_stat, 0)

        total_dmg = self.base_dmg + (stat_value * self.scaling)

        if self.name == "combo_ender":
            cooldown_count = len(user.cooldowns)
            if "combo_ender" in user.cooldowns:
                cooldown_count -= 1

            bonus = self.base_dmg * 0.2 * cooldown_count
            total_dmg += bonus

        total_dmg = round(total_dmg)

        if self.dmg_type == "blunt":
            total_dmg = max(0, total_dmg - target.df)

        target.take_dmg(total_dmg)

        return total_dmg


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
    def __init__(self, effect_id, name, verb, yx):
        self.effect_id = effect_id
        self.name = name
        self.verb = verb
        self.yx = yx

    def movement_logic(self, user, target):
        uy, ux = user.position
        ty, tx = target.position
        y, x = (0, 0)

        if self.name == "movement_vault":
            if uy == ty:
                if ux > tx:
                    x += 2
                elif ux < tx:
                    x -= 2
            elif ux == tx:
                if uy > ty:
                    y -= 2
                elif uy < ty:
                    y += 2

        yx = (y, x)

        return yx

    def apply(self, user, target, now, game_map, enemies):
        movement_action = MovementEffect(
            effect_id=self.effect_id,
            name=self.name,
            verb=self.verb,
            yx=self.movement_logic(user, target)
        )

        dy, dx = movement_action.yx

        next_y, next_x = user.future_position(dy, dx)

        dy, dx = collision_check(game_map, BLOCKED_CELLS, dy, dx, next_y, next_x)
        if (dy, dx) == (0, 0):
            return False

        for enemy in enemies:
            if enemy.alive and enemy is not user:
                if entity_collision_check(enemy, next_y, next_x):
                    return False

        user.move(dy, dx)

        return True