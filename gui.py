"""Tkinter interface for the Tic-Tac-Toe minimax game."""

import tkinter as tk
from tkinter import ttk

from engine import AI, HUMAN, best_move, check_winner, is_draw


class TicTacToeGUI:
    """A small, self-contained graphical interface for playing against the AI."""

    BG = "#101827"
    PANEL = "#182337"
    CELL = "#202e45"
    CELL_HOVER = "#293a55"
    GRID = "#40516b"
    TEXT = "#f1f5f9"
    MUTED = "#9aaac0"
    X_COLOR = "#60a5fa"
    O_COLOR = "#fbbf24"
    WIN_COLOR = "#34d399"

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe | Minimax")
        self.root.configure(bg=self.BG)
        self.root.resizable(False, False)

        self.board = [" " for _ in range(9)]
        self.game_over = False
        self.ai_job = None
        self.winning_line = None

        self._configure_styles()
        self._build_layout()
        self._draw_board()

    def _configure_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure(
            "Restart.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(16, 10),
            foreground=self.BG,
            background="#e2e8f0",
            borderwidth=0,
        )
        style.map("Restart.TButton", background=[("active", "#ffffff")])

    def _build_layout(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=28, pady=24)
        outer.pack()

        tk.Label(
            outer,
            text="TIC-TAC-TOE",
            bg=self.BG,
            fg=self.TEXT,
            font=("Segoe UI", 22, "bold"),
        ).pack()
        tk.Label(
            outer,
            text="A perfect-play challenge powered by Minimax",
            bg=self.BG,
            fg=self.MUTED,
            font=("Segoe UI", 10),
        ).pack(pady=(3, 18))

        self.status_var = tk.StringVar(value="Your turn — you are X")
        status_panel = tk.Frame(outer, bg=self.PANEL, padx=16, pady=12)
        status_panel.pack(fill="x", pady=(0, 14))
        self.status_label = tk.Label(
            status_panel,
            textvariable=self.status_var,
            bg=self.PANEL,
            fg=self.TEXT,
            font=("Segoe UI", 11, "bold"),
        )
        self.status_label.pack()

        self.canvas = tk.Canvas(
            outer,
            width=390,
            height=390,
            bg=self.BG,
            highlightthickness=0,
            cursor="hand2",
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self._on_click)
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda _event: self._draw_board())

        footer = tk.Frame(outer, bg=self.BG)
        footer.pack(fill="x", pady=(14, 0))
        tk.Label(
            footer,
            text="YOU  X",
            bg=self.BG,
            fg=self.X_COLOR,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")
        ttk.Button(
            footer,
            text="New game",
            style="Restart.TButton",
            command=self.new_game,
        ).pack(side="right")
        tk.Label(
            footer,
            text="AI  O",
            bg=self.BG,
            fg=self.O_COLOR,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="right", padx=(0, 18))

    def _cell_at(self, x, y):
        padding = 6
        board_size = 378
        if not (padding <= x < padding + board_size and padding <= y < padding + board_size):
            return None
        col = min(2, int((x - padding) / (board_size / 3)))
        row = min(2, int((y - padding) / (board_size / 3)))
        return row * 3 + col

    def _on_click(self, event):
        if self.game_over or self.ai_job is not None:
            return
        index = self._cell_at(event.x, event.y)
        if index is None or self.board[index] != " ":
            return

        self.board[index] = HUMAN
        self._draw_board()
        if self._finish_if_needed(HUMAN):
            return

        self.status_var.set("Minimax is thinking…")
        self.canvas.configure(cursor="arrow")
        self.ai_job = self.root.after(320, self._play_ai)

    def _play_ai(self):
        self.ai_job = None
        move = best_move(self.board)
        if move is None:
            self._finish_if_needed(AI)
            return

        self.board[move] = AI
        self._draw_board()
        if not self._finish_if_needed(AI):
            self.status_var.set("Your turn — you are X")
            self.canvas.configure(cursor="hand2")

    def _finish_if_needed(self, player):
        if check_winner(self.board, player):
            self.game_over = True
            self.winning_line = self._winning_positions(player)
            if player == HUMAN:
                self.status_var.set("You win! Great move.")
            else:
                self.status_var.set("Minimax wins this round.")
            self.canvas.configure(cursor="arrow")
            self._draw_board()
            return True
        if is_draw(self.board):
            self.game_over = True
            self.status_var.set("It's a draw — the AI played perfectly.")
            self.canvas.configure(cursor="arrow")
            return True
        return False

    def _winning_positions(self, player):
        lines = (
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6),
        )
        return next((line for line in lines if all(self.board[i] == player for i in line)), None)

    def _on_motion(self, event):
        index = self._cell_at(event.x, event.y)
        if not self.game_over and self.ai_job is None and index is not None and self.board[index] == " ":
            self.canvas.configure(cursor="hand2")
        else:
            self.canvas.configure(cursor="arrow")
        self._draw_board(hover=index)

    def _draw_board(self, hover=None):
        self.canvas.delete("all")
        pad, size = 6, 378
        cell_size = size / 3

        for index in range(9):
            row, col = divmod(index, 3)
            x1, y1 = pad + col * cell_size, pad + row * cell_size
            x2, y2 = x1 + cell_size, y1 + cell_size
            fill = self.CELL_HOVER if index == hover and self.board[index] == " " and not self.game_over else self.CELL
            self.canvas.create_rectangle(
                x1 + 4, y1 + 4, x2 - 4, y2 - 4,
                fill=fill, outline="", width=0,
            )

            mark = self.board[index]
            center_x, center_y = (x1 + x2) / 2, (y1 + y2) / 2
            if mark == HUMAN:
                inset = 31
                self.canvas.create_line(
                    x1 + inset, y1 + inset, x2 - inset, y2 - inset,
                    fill=self.X_COLOR, width=9, capstyle="round",
                )
                self.canvas.create_line(
                    x2 - inset, y1 + inset, x1 + inset, y2 - inset,
                    fill=self.X_COLOR, width=9, capstyle="round",
                )
            elif mark == AI:
                inset = 31
                self.canvas.create_oval(
                    center_x - (cell_size / 2 - inset),
                    center_y - (cell_size / 2 - inset),
                    center_x + (cell_size / 2 - inset),
                    center_y + (cell_size / 2 - inset),
                    outline=self.O_COLOR, width=9,
                )

        if self.winning_line:
            first, last = self.winning_line[0], self.winning_line[-1]
            r1, c1 = divmod(first, 3)
            r2, c2 = divmod(last, 3)
            self.canvas.create_line(
                pad + c1 * cell_size + cell_size / 2,
                pad + r1 * cell_size + cell_size / 2,
                pad + c2 * cell_size + cell_size / 2,
                pad + r2 * cell_size + cell_size / 2,
                fill=self.WIN_COLOR, width=5, capstyle="round",
            )

    def new_game(self):
        if self.ai_job is not None:
            self.root.after_cancel(self.ai_job)
            self.ai_job = None
        self.board = [" " for _ in range(9)]
        self.game_over = False
        self.winning_line = None
        self.status_var.set("Your turn — you are X")
        self.canvas.configure(cursor="hand2")
        self._draw_board()


def run():
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()
