import tkinter as tk
from tkinter import simpledialog

UNKNOWN = -1
MINE = -2
SAFE = -3


class Cell:
    def __init__(self):
        self.value = UNKNOWN
        self.button = None


class MinesweeperSolverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Minesweeper Solver")

        self.width = simpledialog.askinteger("Width", "Enter width:", minvalue=5, maxvalue=30)
        self.height = simpledialog.askinteger("Height", "Enter height:", minvalue=5, maxvalue=30)

        self.grid = [[Cell() for _ in range(self.width)] for _ in range(self.height)]

        self.frame = tk.Frame(root)
        self.frame.pack()

        self.create_grid()

    # --------------------------
    # GRID
    # --------------------------

    def create_grid(self):
        for r in range(self.height):
            for c in range(self.width):
                btn = tk.Button(
                    self.frame,
                    width=3,
                    height=1,
                    text=" ",
                    command=lambda r=r, c=c: self.set_number(r, c),
                )
                btn.bind("<Button-3>", lambda e, r=r, c=c: self.mark_unknown(r, c))
                btn.grid(row=r, column=c)
                self.grid[r][c].button = btn

    # --------------------------
    # USER INPUT
    # --------------------------

    def set_number(self, r, c):
        val = simpledialog.askinteger("Cell", "Enter number (0-8):", minvalue=0, maxvalue=8)
        if val is not None:
            self.grid[r][c].value = val
            self.grid[r][c].button.config(text=str(val), bg="lightblue")
            self.auto_solve()

    def mark_unknown(self, r, c):
        self.grid[r][c].value = UNKNOWN
        self.grid[r][c].button.config(text=" ", bg="white")
        self.auto_solve()

    # --------------------------
    # NEIGHBORS
    # --------------------------

    def neighbors(self, r, c):
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.height and 0 <= nc < self.width:
                    yield nr, nc

    # --------------------------
    # AUTO SOLVER ENGINE
    # --------------------------

    def auto_solve(self):
        changed = True

        while changed:
            changed = self.apply_deduction()

        self.make_recommendation()

    # --------------------------
    # DEDUCTION (100% LOGIC ONLY)
    # --------------------------

    def apply_deduction(self):
        changed = False

        for r in range(self.height):
            for c in range(self.width):
                cell = self.grid[r][c]

                if isinstance(cell.value, int) and cell.value >= 0:
                    unknowns = []
                    mines = 0

                    for nr, nc in self.neighbors(r, c):
                        ncell = self.grid[nr][nc]

                        if ncell.value == UNKNOWN:
                            unknowns.append((nr, nc))
                        elif ncell.value == MINE:
                            mines += 1

                    remaining = cell.value - mines

                    # ALL MINES
                    if remaining == len(unknowns) and len(unknowns) > 0:
                        for nr, nc in unknowns:
                            changed |= self.set_mine(nr, nc)

                    # ALL SAFE
                    elif remaining == 0 and len(unknowns) > 0:
                        for nr, nc in unknowns:
                            changed |= self.set_safe(nr, nc)

        return changed

    # --------------------------
    # AUTO ACTIONS
    # --------------------------

    def set_mine(self, r, c):
        cell = self.grid[r][c]
        if cell.value != MINE:
            cell.value = MINE
            cell.button.config(text="💣", bg="red")
            return True
        return False

    def set_safe(self, r, c):
        cell = self.grid[r][c]
        if cell.value == UNKNOWN:
            cell.value = SAFE
            cell.button.config(text="✓", bg="lightgreen")
            return True
        return False

    # --------------------------
    # RECOMMENDATION (OPTIONAL GUIDE)
    # --------------------------

    def make_recommendation(self):
        risk_map = [[0 for _ in range(self.width)] for _ in range(self.height)]

        for r in range(self.height):
            for c in range(self.width):
                cell = self.grid[r][c]

                if isinstance(cell.value, int) and cell.value >= 0:
                    unknowns = []
                    flagged = 0

                    for nr, nc in self.neighbors(r, c):
                        ncell = self.grid[nr][nc]

                        if ncell.value == UNKNOWN:
                            unknowns.append((nr, nc))
                        elif ncell.value == MINE:
                            flagged += 1

                    remaining = cell.value - flagged

                    if unknowns and remaining > 0:
                        prob = remaining / len(unknowns)

                        for nr, nc in unknowns:
                            risk_map[nr][nc] += prob

        best = None
        best_score = float("inf")

        for r in range(self.height):
            for c in range(self.width):
                if self.grid[r][c].value == UNKNOWN:
                    score = risk_map[r][c]

                    if score < best_score:
                        best_score = score
                        best = (r, c)

        # Clear highlights
        for r in range(self.height):
            for c in range(self.width):
                if self.grid[r][c].value == UNKNOWN:
                    self.grid[r][c].button.config(bg="white")

        if best:
            r, c = best
            self.grid[r][c].button.config(bg="yellow")


if __name__ == "__main__":
    root = tk.Tk()
    app = MinesweeperSolverGUI(root)
    root.mainloop()
