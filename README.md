# Dragon Battle

A turn-based boss-fight game for the terminal, written in Python with no
runtime dependencies. Pick a hero, beat three bosses in a row, and choose an
upgrade between stages.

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

## Project Structure

```text
dragon-battle/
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
├── .env.example
├── .gitignore
├── pyproject.toml
├── setup_env.ps1
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Getting Started

Requires Python 3.12 or newer. This creates `.venv` and installs everything:

```powershell
.\setup_env.ps1
```

Then activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Run the Game

```powershell
python -m src.main
```

## Code Quality

```powershell
ruff check .
ruff format .
```

## Testing

```powershell
python -m pytest -v
```

## Code Coverage

```powershell
python -m pytest --cov=src --cov-report=term-missing
```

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

## Scratch Folder

Use `scratch/` for quick experiments and throwaway files. Git ignores
everything in it except its README, so nothing there can be committed or
pushed by mistake. Ruff and pytest skip it too.

## Debugging

Available VS Code debug configurations:

- Python: Current File
- Python: Main Module
- Python: Debug Tests

---

## 👨‍💻 Author

**Mohamed Nabel**  
*Procurement & Operations Professional | Python Automation*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/mohamed-nabel-abdeldayem-b80174a5)
[![GitHub](https://img.shields.io/badge/GitHub-mohamednabel91-181717?style=flat&logo=github)](https://github.com/mohamednabel91)
