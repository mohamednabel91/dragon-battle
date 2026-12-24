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


@pytest.fixture
def games(monkeypatch):
    """Replace the real game with a counter, to test only what follows it."""
    played = []
    monkeypatch.setattr(main, "start_game", lambda: played.append("game"))
    return played


@pytest.mark.parametrize("answer", ["n", "N", "no", " No "])
def test_answering_no_ends_the_program(monkeypatch, capsys, games, answer):
    feed(monkeypatch, answer)
    main.main()
    assert len(games) == 1
    assert "Thanks for playing!" in capsys.readouterr().out


@pytest.mark.parametrize("answer", ["y", "Y", "yes", "YES"])
def test_answering_yes_starts_another_game(monkeypatch, capsys, games, answer):
    feed(monkeypatch, answer, "n")
    main.main()
    assert len(games) == 2
    assert capsys.readouterr().out.count("Thanks for playing!") == 1


def test_invalid_play_again_answer_asks_again(monkeypatch, capsys, games):
    feed(monkeypatch, "maybe", "", "n")
    main.main()
    assert len(games) == 1
    assert capsys.readouterr().out.count("Invalid choice") == 2


def test_ctrl_c_at_play_again_exits_cleanly(monkeypatch, capsys, games):
    def press_ctrl_c(_):
        raise KeyboardInterrupt

    monkeypatch.setattr("builtins.input", press_ctrl_c)
    main.main()
    out = capsys.readouterr().out
    assert len(games) == 1
    assert "Game closed" in out
    assert "Thanks for playing!" not in out


@pytest.mark.parametrize("won", [True, False])
def test_new_game_starts_from_hero_selection(monkeypatch, capsys, won):
    heroes = []

    def fight(hero, boss):
        heroes.append(hero.name)
        return won

    monkeypatch.setattr(main, "start_battle", fight)
    upgrades = ["1", "1"] if won else []
    feed(monkeypatch, "1", *upgrades, "y", "3", *upgrades, "n")
    main.main()
    battles = 3 if won else 1
    assert heroes == ["Shadow"] * battles + ["Guardian"] * battles
    assert "Thanks for playing!" in capsys.readouterr().out
