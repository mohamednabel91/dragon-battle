# Dragon Battle

[![tests](https://github.com/mohamednabel91/dragon-battle/actions/workflows/tests.yml/badge.svg)](https://github.com/mohamednabel91/dragon-battle/actions/workflows/tests.yml)

A turn-based boss-fight game for the terminal, written in Python with no
runtime dependencies. Pick a hero, beat three bosses in a row, and choose an
upgrade between stages.

**Version 1.0.1** lets you play again after a win or a loss without restarting
the program.

---

## How to Play

| Key | Action | Effect |
| --- | --- | --- |
| 1 | Attack | Normal damage, with a 15% chance of a critical hit (x2) |
| 2 | Heal | Uses one potion to restore up to 40 HP |
| 3 | Power Strike | Double damage, ready again on the third turn after use |
| 4 | Defend | Halves the boss's next hit this turn |

The status panel always shows the boss's next move. A boss makes a few normal
attacks, spends one turn charging (no damage), then lands a heavy attack for
triple damage. Attack while it charges, and defend against the heavy attack.

HP and potions are fully restored before every stage.

After a win or a loss, answer `y` to start a new game from hero selection, or
`n` to quit.

### Heroes

| Hero | HP | Attack | Potions |
| --- | --- | --- | --- |
| Shadow | 120 | 22 | 3 |
| Berserker | 100 | 28 | 2 |
| Guardian | 150 | 18 | 4 |

### Bosses

| Stage | Boss | HP | Attack |
| --- | --- | --- | --- |
| 1 | Goblin | 150 | 18 |
| 2 | Orc Warrior | 230 | 21 |
| 3 | Abyssal Dragon | 270 | 23 |

### Upgrades

Choose one after stages 1 and 2: +30 max HP, +4 attack, or +2 potions.

All of these numbers live in `src/data.py`, so the balance can be changed
without touching the game code.

---

## Sample Turn

Two turns from a real game against the Goblin. Shadow attacks while the boss
charges, then defends and takes half of the heavy attack:

```text
=============================================
🧙 Shadow: 106/120 HP | 🧪 Potions: 2/3 | 💥 Strike: ✅ Ready
🐉 Goblin: 106 HP
👉 Boss's next move: ⚠️  Charging (no damage this turn)
=============================================
Choose action (1 = Attack, 2 = Heal, 3 = Power Strike, 4 = Defend): 1
⚔️  🎯 CRITICAL! Shadow attacks Goblin for 40 damage! (Goblin HP: 66)

⚠️  Goblin is charging! The HEAVY ATTACK lands right after your next move! 🔥

=============================================
🧙 Shadow: 106/120 HP | 🧪 Potions: 2/3 | 💥 Strike: ✅ Ready
🐉 Goblin: 66 HP
👉 Boss's next move: 🔥 HEAVY ATTACK (x3 damage) - Defend now!
=============================================
Choose action (1 = Attack, 2 = Heal, 3 = Power Strike, 4 = Defend): 4
🛡️  Shadow is defending! The next hit deals half damage.

🔥 Goblin unleashes a HEAVY ATTACK on Shadow for 30 damage! (Shadow HP: 76)
```

---

## Project Structure

```text
dragon-battle/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .vscode/
│   ├── settings.json
│   ├── launch.json
│   ├── tasks.json
│   └── extensions.json
├── scratch/
│   └── README.md
├── src/
│   ├── __init__.py
│   ├── battle.py
│   ├── characters.py
│   ├── data.py
│   └── main.py
├── tests/
│   ├── test_battle.py
│   ├── test_characters.py
│   └── test_main.py
├── .gitignore
├── LICENSE
├── pyproject.toml
├── setup_env.ps1
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

---

## Getting Started

Requires Python 3.12 or newer. This creates `.venv` and installs everything:

```powershell
.\setup_env.ps1
```

Then activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## Run the Game

```powershell
python -m src.main
```

---

## Code Quality

```powershell
ruff check .
ruff format .
```

---

## Testing

```powershell
python -m pytest -v
```

GitHub Actions runs Ruff and the tests on every push to `main` and on every
pull request, on Windows and Linux, with Python 3.12 and the latest stable
release.

---

## Code Coverage

```powershell
python -m pytest --cov=src --cov-report=term-missing
```

---

## VS Code Tasks

Run from **Terminal > Run Task...** (or `Ctrl+Shift+P` > *Tasks: Run Task*).
All tasks use `.venv\Scripts\python.exe` directly, so the environment does not
need to be activated first.

| Task | Shortcut | What it does |
| --- | --- | --- |
| Full Check (format > lint > tests) | `Ctrl+Shift+B` | Ruff format, Ruff lint, then pytest with coverage; stops at the first failure |
| 3. Pytest: all + coverage | Default test task | All tests with missing-lines coverage |
| Pytest: current file | - | Tests in the file open in the editor |
| Pytest: last failed | - | Re-runs only the tests that failed last time |
| Ruff: lint + auto-fix | - | Applies Ruff's safe automatic fixes |
| Coverage: open HTML report | - | Builds `htmlcov/` and opens it in the browser |
| Setup: install dev requirements | - | Installs `requirements-dev.txt` into `.venv` |

`extensions.json` makes VS Code suggest the recommended extensions when the
project is opened on a new machine.

---

## Scratch Folder

Use `scratch/` for quick experiments and throwaway files. Git ignores
everything in it except its README, so nothing there can be committed or
pushed by mistake. Ruff and pytest skip it too.

---

## Debugging

Available VS Code debug configurations:

- Python: Current File
- Python: Main Module
- Python: Debug Tests

---

## Version History

### v1.0.1

- Fixed the game closing right after a win or a loss. It now asks whether to
  play again, and a new game starts from hero selection.
- Added tests for the play again question.

### v1.0.0

- Three heroes with different HP, attack, and potions.
- Three boss stages with an upgrade to choose after each of the first two.
- Four actions per turn: attack, heal, Power Strike, and defend.
- Bosses show their next move and charge before a heavy attack.
- Pressing `Ctrl+C` during a game closes it with a short message.
- Automated tests and Ruff checks run on GitHub Actions.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Mohamed Nabel**  
*Procurement & Operations Professional | Python Automation*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/mohamed-nabel-abdeldayem-b80174a5)
[![GitHub](https://img.shields.io/badge/GitHub-mohamednabel91-181717?style=flat&logo=github)](https://github.com/mohamednabel91)
