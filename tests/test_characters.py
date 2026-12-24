# =============================================================================
# Project     : Dragon Battle
# File        : test_characters.py
# Description : Tests damage, healing, defending, cooldowns and the boss attack cycle.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests damage, healing, defending, cooldowns and the boss attack cycle."""

import pytest

from src import characters
from src.characters import Boss, Character, Hero


@pytest.fixture
def hero():
    return Hero("Hero", 100, 20, potions=2)


@pytest.fixture
def boss():
    return Boss("Boss", 1000, 10, charge_every=4)


@pytest.fixture
def no_crit(monkeypatch):
    monkeypatch.setattr(characters.random, "random", lambda: 0.99)


@pytest.fixture
def fixed_damage(monkeypatch):
    monkeypatch.setattr(Character, "roll_damage", lambda self: self.attack_power)


def test_hp_never_goes_below_zero(hero):
    hero.take_damage(500)
    assert hero.hp == 0
    assert not hero.is_alive()


def test_damage_roll_stays_within_20_percent(hero):
    rolls = {hero.roll_damage() for _ in range(500)}
    assert min(rolls) >= 16
    assert max(rolls) <= 24


def test_normal_attack(hero, boss, fixed_damage, no_crit):
    hero.attack(boss)
    assert boss.hp == 980


def test_critical_attack_doubles_damage(hero, boss, fixed_damage, monkeypatch, capsys):
    monkeypatch.setattr(characters.random, "random", lambda: 0.0)
    hero.attack(boss)
    assert boss.hp == 960
    assert "CRITICAL" in capsys.readouterr().out


def test_heal_is_capped_and_reports_real_amount(hero, capsys):
    hero.hp = 90
    assert hero.heal()
    assert (hero.hp, hero.potions) == (100, 1)
    assert "healed 10 HP" in capsys.readouterr().out


def test_heal_at_full_hp_keeps_the_potion(hero):
    assert not hero.heal()
    assert hero.potions == 2


def test_heal_without_potions(hero):
    hero.hp, hero.potions = 50, 0
    assert not hero.heal()
    assert hero.hp == 50


def test_defend_halves_damage_until_next_turn(hero):
    hero.defend()
    hero.take_damage(40)
    assert hero.hp == 80
    hero.start_turn()
    hero.take_damage(40)
    assert hero.hp == 40


def test_power_strike_cooldown(hero, boss, fixed_damage, capsys):
    assert hero.power_strike(boss)
    assert boss.hp == 960

    hero.start_turn()
    assert not hero.power_strike(boss)
    assert "2 turns left" in capsys.readouterr().out
    hero.start_turn()
    assert not hero.power_strike(boss)
    assert "1 turn left" in capsys.readouterr().out
    assert boss.hp == 960

    hero.start_turn()
    assert hero.power_strike(boss)


def test_full_restore(hero, boss):
    hero.power_strike(boss)
    hero.defend()
    hero.hp, hero.potions = 1, 0
    hero.full_restore()
    assert (hero.hp, hero.potions) == (100, 2)
    assert hero.power_strike_cooldown == 0
    assert not hero.is_defending


def test_boss_cycle_matches_announced_move(hero, boss, fixed_damage, no_crit):
    hero.hp = hero.max_hp = 1000
    expected = [("Normal", 10)] * 3 + [("Charging", 0), ("HEAVY", 30)]
    for move, damage in expected * 2:
        before = hero.hp
        assert move in boss.next_move()
        boss.attack(hero)
        assert before - hero.hp == damage
