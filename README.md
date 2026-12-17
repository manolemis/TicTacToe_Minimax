# Tic-Tac-Toe with Minimax

A desktop Tic-Tac-Toe game where you play as **X** against an AI that plays as **O**. The AI uses the Minimax search algorithm to examine possible moves and choose an optimal one. With optimal play from both sides, the game ends in a draw.

## Features

- A graphical 3 × 3 game board built with Python's Tkinter library.
- The human player goes first as **X**; the AI responds as **O**.
- Minimax searches the possible game outcomes to select the AI's move.
- The interface displays whose turn it is and whether the game was won, lost, or drawn.
- A **New game** button resets the board.

## How the code works

- `engine.py` contains the game rules and AI: it checks for wins and draws, finds empty cells, evaluates board positions, and uses the recursive `minimax()` function and `best_move()` to choose the AI's move.
- `gui.py` creates the Tkinter window and board, handles player clicks, calls the game engine for the AI's response, and displays the result.
- `main.py` starts the graphical application.
- `requirements.txt` is not used to install dependencies. The game uses only Python's standard library and has no third-party package requirements.

## Tools and technologies

- **Python 3** for the game and its logic.
- **Tkinter** for the desktop graphical user interface.
- **Minimax** for adversarial game-tree search. The AI evaluates terminal positions as a win (`1`), draw (`0`), or loss (`-1`) from its perspective.
- **Python `venv`** for an isolated project environment.

## Run with Git Bash

Install Python 3 and Git Bash, then open Git Bash in the project folder. Create and activate a virtual environment, then launch the game:

```bash
python3 -m venv .venv
source .venv/Scripts/activate  # Git Bash on Windows
# On macOS or Linux, use: source .venv/bin/activate
python main.py
```

To play again later, open Git Bash in the project folder, activate the existing environment with the command for your operating system, and run:

```bash
python main.py
```

Tkinter is included with many Python distributions. If Python reports `No module named tkinter`, install a Python distribution that includes Tcl/Tk. Tkinter is a standard-library module and cannot be installed using `requirements.txt`.
