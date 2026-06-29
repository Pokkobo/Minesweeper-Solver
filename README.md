Minesweeper Solver GUI

A Python-based Minesweeper assistant built with Tkinter that helps players solve Minesweeper boards using logical deduction.

Features

- Interactive GUI grid (custom width and height)
- Manual input of known Minesweeper numbers (0–8)
- Automatic logic-based deduction:
- Identifies guaranteed mines
- Marks guaranteed safe cells
- Risk analysis system to suggest the safest next move

Visual feedback:
bomb symbols = Mines
✓ = Safe tiles
yellow tile for Recommended move

How It Works

The solver uses constraint-based reasoning:

Each numbered cell enforces a constraint on surrounding unknown tiles
If remaining mines = unknown tiles → all are mines
If remaining mines = 0 → all are safe
Otherwise, it builds a probability-based risk map to suggest moves


Tech Stack
- Python 3
- Tkinter (GUI)
- Constraint-based logic system

How to Run

in bash
python main.py
