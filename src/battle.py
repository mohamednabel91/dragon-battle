# =============================================================================
# Project     : Dragon Battle
# File        : battle.py
# Description : Runs a turn-based battle between a hero and a boss.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Runs a turn-based battle between a hero and a boss."""


def show_status(hero, boss):
    print("\n" + "=" * 45)
    cd = (
        "✅ Ready"
        if hero.power_strike_cooldown == 0
        else f"⏳ {hero.power_strike_cooldown}"
    )
    print(
        f"🧙 {hero.name}: {hero.hp}/{hero.max_hp} HP | 🧪 Potions: {hero.potions}/{hero.max_potions} | 💥 Strike: {cd}"
    )
    print(f"🐉 {boss.name}: {boss.hp} HP")
    print(f"👉 Boss's next move: {boss.next_move()}")
    print("=" * 45)


def start_battle(hero, boss):
    print(f"⚔️  Battle starts: {hero.name} vs {boss.name}!\n")

    while hero.is_alive() and boss.is_alive():
        hero.start_turn()
        show_status(hero, boss)

        while True:
            choice = input(
                "Choose action (1 = Attack, 2 = Heal, 3 = Power Strike, 4 = Defend): "
            ).strip()

            if choice == "1":
                hero.attack(boss)
                break
            elif choice == "2":
                if hero.heal():
                    break
            elif choice == "3":
                if hero.power_strike(boss):
                    break
            elif choice == "4":
                hero.defend()
                break
            else:
                print("❌ Invalid choice, try again.")

        if boss.is_alive():
            print()
            boss.attack(hero)

    print("\n" + "=" * 45)
    if hero.is_alive():
        print(f"🏆 {hero.name} defeated {boss.name}! Victory!")
    else:
        print(f"💀 {boss.name} defeated {hero.name}! You lost...")
    print("=" * 45)
    return hero.is_alive()
