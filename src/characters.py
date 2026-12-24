# =============================================================================
# Project     : Dragon Battle
# File        : characters.py
# Description : Defines the hero and boss characters and their combat actions.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Defines the hero and boss characters and their combat actions."""

import random

from src.data import (
    CRIT_CHANCE,
    CRIT_MULTIPLIER,
    HEAVY_ATTACK_MULTIPLIER,
    POTION_HEAL,
    POWER_STRIKE_COOLDOWN,
    POWER_STRIKE_MULTIPLIER,
)


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
        return amount, self.hp

    def roll_damage(self):
        return random.randint(
            int(self.attack_power * 0.8), int(self.attack_power * 1.2)
        )

    def attack(self, target):
        damage = self.roll_damage()
        is_crit = random.random() < CRIT_CHANCE
        if is_crit:
            damage *= CRIT_MULTIPLIER

        dmg, hp = target.take_damage(damage)
        crit_text = "🎯 CRITICAL! " if is_crit else ""
        print(
            f"⚔️  {crit_text}{self.name} attacks {target.name} for {dmg} damage! "
            f"({target.name} HP: {hp})"
        )


class Hero(Character):
    def __init__(self, name, hp, attack_power, potions=3):
        super().__init__(name, hp, attack_power)
        self.max_hp = hp
        self.potions = potions
        self.max_potions = potions
        self.power_strike_cooldown = 0
        self.is_defending = False

    def take_damage(self, amount):
        if self.is_defending:
            amount //= 2
        return super().take_damage(amount)

    def defend(self):
        self.is_defending = True
        print(f"🛡️  {self.name} is defending! The next hit deals half damage.")

    def heal(self, amount=POTION_HEAL):
        if self.potions <= 0:
            print(f"{self.name} has no potions left! 🚫")
            return False
        if self.hp == self.max_hp:
            print(f"{self.name} is already at full HP!")
            return False

        healed = min(amount, self.max_hp - self.hp)
        self.hp += healed
        self.potions -= 1
        print(
            f"🧪 {self.name} used a potion and healed {healed} HP! "
            f"(HP: {self.hp}/{self.max_hp} | Potions left: {self.potions})"
        )
        return True

    def power_strike(self, target):
        if self.power_strike_cooldown > 0:
            unit = "turn" if self.power_strike_cooldown == 1 else "turns"
            print(
                f"⏳ Power Strike is on cooldown ({self.power_strike_cooldown} {unit} left)!"
            )
            return False

        damage = self.roll_damage() * POWER_STRIKE_MULTIPLIER
        dmg, hp = target.take_damage(damage)
        print(
            f"💥 {self.name} uses POWER STRIKE on {target.name} for {dmg} damage! "
            f"({target.name} HP: {hp})"
        )
        self.power_strike_cooldown = POWER_STRIKE_COOLDOWN
        return True

    def start_turn(self):
        self.is_defending = False
        if self.power_strike_cooldown > 0:
            self.power_strike_cooldown -= 1

    def full_restore(self):
        self.hp = self.max_hp
        self.potions = self.max_potions
        self.power_strike_cooldown = 0
        self.is_defending = False


class Boss(Character):
    def __init__(self, name, hp, attack_power, charge_every=4):
        super().__init__(name, hp, attack_power)
        self.charge_every = charge_every
        self.normal_attacks = 0
        self.is_charging = False

    def will_charge(self):
        return not self.is_charging and self.normal_attacks == self.charge_every - 1

    def next_move(self):
        if self.is_charging:
            return f"🔥 HEAVY ATTACK (x{HEAVY_ATTACK_MULTIPLIER} damage) - Defend now!"
        if self.will_charge():
            return "⚠️  Charging (no damage this turn)"
        return "⚔️  Normal attack"

    def attack(self, target):
        if self.is_charging:
            self.is_charging = False
            dmg, hp = target.take_damage(self.roll_damage() * HEAVY_ATTACK_MULTIPLIER)
            print(
                f"🔥 {self.name} unleashes a HEAVY ATTACK on {target.name} for {dmg} damage! "
                f"({target.name} HP: {hp})"
            )
        elif self.will_charge():
            self.normal_attacks = 0
            self.is_charging = True
            print(
                f"⚠️  {self.name} is charging! The HEAVY ATTACK lands right after your next move! 🔥"
            )
        else:
            self.normal_attacks += 1
            super().attack(target)
