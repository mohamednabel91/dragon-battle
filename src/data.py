# =============================================================================
# Project     : Dragon Battle
# File        : data.py
# Description : Holds every balance number: combat rules, heroes, bosses and upgrades.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Holds every balance number: combat rules, heroes, bosses and upgrades."""

CRIT_CHANCE = 0.15
CRIT_MULTIPLIER = 2
POTION_HEAL = 40
POWER_STRIKE_MULTIPLIER = 2
POWER_STRIKE_COOLDOWN = 3
HEAVY_ATTACK_MULTIPLIER = 3

# Menu key: (name, HP, attack power, potions)
HEROES = {
    "1": ("Shadow", 120, 22, 3),
    "2": ("Berserker", 100, 28, 2),
    "3": ("Guardian", 150, 18, 4),
}

# In stage order: (name, HP, attack power, charge_every)
# charge_every=4 means 3 normal attacks, then a charge turn, then a heavy attack.
BOSSES = [
    ("Goblin", 150, 18, 5),
    ("Orc Warrior", 230, 21, 4),
    ("Abyssal Dragon", 270, 23, 4),
]

# Menu key: (description, stat, amount)
UPGRADES = {
    "1": ("+30 Max HP", "hp", 30),
    "2": ("+4 Attack", "attack", 4),
    "3": ("+2 Potions", "potion", 2),
}
