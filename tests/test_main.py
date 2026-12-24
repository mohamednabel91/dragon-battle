# =============================================================================
# Project     : Dragon Battle
# File        : test_main.py
# Description : Tests hero selection, upgrades and the full game flow.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests hero selection, upgrades and the full game flow."""

import pytest

from src import main
from src.characters import Hero


def feed(monkeypatch, *choices):
    remaining = iter(choices)
    monkeypatch.setattr("builtins.input", lambda _: next(remaining))


def test_choose_hero_retries_invalid_choice(monkeypatch):
    feed(monkeypatch, "7", "3")
    assert main.choose_hero().name == "Guardian"


@pytest.mark.parametrize(
    ("choice", "expected"),
    [("1", (130, 20, 2)), ("2", (100, 24, 2)), ("3", (100, 20, 4))],
)
def test_upgrades(monkeypatch, choice, expected):
    hero = Hero("Hero", 100, 20, potions=2)
    feed(monkeypatch, "x", choice)
    main.choose_upgrade(hero)
    assert (hero.max_hp, hero.attack_power, hero.max_potions) == expected


def test_winning_every_stage(monkeypatch, capsys):
    stages = []

    def win(hero, boss):
        assert hero.hp == hero.max_hp
        stages.append(boss.name)
        hero.hp = 1
        return True

    monkeypatch.setattr(main, "start_battle", win)
    feed(monkeypatch, "1", "1", "2")
    main.start_game()
    assert stages == ["Goblin", "Orc Warrior", "Abyssal Dragon"]
    assert "YOU WIN" in capsys.readouterr().out


def test_losing_ends_the_game(monkeypatch, capsys):
    monkeypatch.setattr(main, "start_battle", lambda hero, boss: False)
    feed(monkeypatch, "1")
    main.start_game()
    assert "You fell at stage 1" in capsys.readouterr().out


@pytest.mark.parametrize("error", [KeyboardInterrupt, EOFError])
def test_quitting_mid_game_exits_cleanly(monkeypatch, capsys, error):
    def quit_game(_):
        raise error

    monkeypatch.setattr("builtins.input", quit_game)
    main.main()
    assert "Game closed" in capsys.readouterr().out
