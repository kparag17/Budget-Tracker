# Personal Budget Tracker

A small command-line app that records expenses and saves them on your computer. You can add an expense, list everything you have recorded, and see the total spent. Data is stored in `expenses.json` in the same folder as the script.

## Requirements

- Python 3

The script uses only the Python standard library (`json` and `os`). No extra packages to install.

## Run

From this folder:

```bash
python first.py
```

On some setups the command is `python3` instead of `python`.

## Menu

The program prints this menu and waits for a choice:

| Choice | What it does |
| --- | --- |
| 1 | Lists every expense (name, category, and amount in rupees) and prints the total spent. If nothing has been saved yet, it says no expenses are recorded. |
| 2 | Asks for a name, a category, and an amount, then adds that expense to the current session. The amount must be a number. |
| 3 | Writes the current list to `expenses.json` and exits. |

Anything other than `1`, `2`, or `3` prints an error and shows the menu again.

Expenses you add stay in memory until you choose **Save and Exit**. Closing the window or stopping the program another way does not write the file.

## Saved data

Each expense is one object in a JSON list:

```json
[
    {
        "name": "Lunch",
        "category": "Food",
        "amount": 250.0
    }
]
```

If `expenses.json` is missing, the app starts with an empty list. If the file exists but is not valid JSON, it also starts empty rather than crashing.

## Files

- `first.py` — the tracker
- `expenses.json` — created the first time you save and exit
