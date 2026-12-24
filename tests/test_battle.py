# =============================================================================
# Project     : Dragon Battle
# File        : test_battle.py
# Description : Tests battle results and player input handling.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests battle results and player input handling."""

from src.battle import start_battle
from src.characters import Boss, Hero


def play(monkeypatch, hero, boss, choices):
    remaining = iter(choices)
    monkeypatch.setattr("builtins.input", lambda _: next(remaining))
    result = start_battle(hero, boss)
    assert next(remaining, None) is None, "Some choices were not used."
    return result


def test_win(monkeypatch, capsys):
    assert play(monkeypatch, Hero("Hero", 100, 20), Boss("Boss", 1, 10), ["1"])
    assert "Hero defeated Boss" in capsys.readouterr().out


def test_loss(monkeypatch, capsys):
    assert not play(monkeypatch, Hero("Hero", 1, 20), Boss("Boss", 900, 10), ["1"])
    assert "You lost" in capsys.readouterr().out


def test_rejected_actions_do_not_use_the_turn(monkeypatch):
    hero = Hero("Hero", 100, 20)
    boss = Boss("Boss", 1, 10)
    # Invalid key and healing at full HP both ask again before the boss acts.
    assert play(monkeypatch, hero, boss, ["9", "2", "3"])
    assert hero.hp == 100
    assert hero.potions == 3


def test_defend_and_cooldown_choices(monkeypatch):
    hero = Hero("Hero", 1000, 20)
    boss = Boss("Boss", 40, 10)
    monkeypatch.setattr(Hero, "roll_damage", lambda self: 15)
    monkeypatch.setattr("src.characters.random.random", lambda: 0.99)
    assert play(monkeypatch, hero, boss, ["3", "3", "4", "2", "1"])
