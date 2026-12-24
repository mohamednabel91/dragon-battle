# =============================================================================
# Project     : Dragon Battle
# File        : main.py
# Description : Runs the game: hero selection, boss stages and upgrades.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Runs the game: hero selection, boss stages and upgrades."""

from src.battle import start_battle
from src.characters import Boss, Hero
from src.data import BOSSES, HEROES, UPGRADES


def choose_hero():
    print("\n" + "=" * 45)
    print("🎮 CHOOSE YOUR HERO:")
    print("=" * 45)
    for key, (name, hp, atk, potions) in HEROES.items():
        print(
            f"  {key}. {name:10s} | HP: {hp:3d} | Attack: {atk:2d} | Potions: {potions}"
        )
    print("=" * 45)

    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice in HEROES:
            name, hp, atk, potions = HEROES[choice]
            print(f"\n✅ You chose {name}!")
            return Hero(name, hp, atk, potions)
        print("❌ Invalid choice, try again.")


def choose_upgrade(hero):
    print("\n" + "=" * 45)
    print("⬆️  CHOOSE AN UPGRADE:")
    print("=" * 45)
    for key, (desc, _, _) in UPGRADES.items():
        print(f"  {key}. {desc}")
    print("=" * 45)

    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice in UPGRADES:
            desc, stat, amount = UPGRADES[choice]
            if stat == "hp":
                hero.max_hp += amount
                hero.hp = hero.max_hp
            elif stat == "attack":
                hero.attack_power += amount
            elif stat == "potion":
                hero.max_potions += amount
                hero.potions = hero.max_potions
            print(f"\n✅ Upgrade applied: {desc}!")
            return
        print("❌ Invalid choice, try again.")


def start_game():
    hero = choose_hero()

    for i, (name, hp, atk, charge) in enumerate(BOSSES, start=1):
        print("\n" + "🔥" * 15)
        print(f"STAGE {i}/{len(BOSSES)}: {name}")
        print("🔥" * 15)

        hero.full_restore()
        boss = Boss(name, hp, atk, charge_every=charge)

        won = start_battle(hero, boss)

        if not won:
            print("\n💀 GAME OVER! You fell at stage", i)
            return

        if i < len(BOSSES):
            choose_upgrade(hero)

    print("\n" + "🎉" * 15)
    print(f"🏆 {hero.name} conquered ALL {len(BOSSES)} bosses! YOU WIN!")
    print("🎉" * 15)


def play_again():
    while True:
        choice = input("\nPlay again? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("❌ Invalid choice, try again.")


def main():
    try:
        while True:
            start_game()
            if not play_again():
                print("\nThanks for playing!")
                return
    except (KeyboardInterrupt, EOFError):
        print("\n\n👋 Game closed. See you next time!")


if __name__ == "__main__":
    main()
