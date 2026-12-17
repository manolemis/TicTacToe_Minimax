# Tic-Tac-Toe with Minimax

A local web application where you play Tic-Tac-Toe as **X** against an AI that plays as **O**. The browser provides the game board, while a Python FastAPI server applies the game rules and asks the Minimax algorithm to choose the AI's move. With optimal play from both sides, the game ends in a draw.

## Features

- Responsive 3-by-3 game board for desktop and mobile browsers.
- Human player goes first as **X**; the AI responds as **O**.
- Minimax searches the possible game outcomes to select an optimal AI move.
- Turn and game result messages, winning line highlight, and a **New game** button.
- Game state is stored in a signed session cookie; no database is needed.

## How the code works

- `engine.py` contains the game rules and AI: it checks for wins and draws, finds empty cells, evaluates board positions, and uses the recursive `minimax()` function and `best_move()` to choose the AI's move.
- `main.py` runs the FastAPI application and provides the game and move API.
- `templates/index.html` contains the page structure.
- `static/style.css` styles the responsive game interface.
- `static/game.js` draws the board, sends player moves to the server, and updates the page.
- `requirements.txt` lists FastAPI and Uvicorn, the ASGI server used to run the application.

## Tools and technologies

- **Python 3** for the game engine and web server.
- **FastAPI** for serving the page and handling game requests.
- **Uvicorn** to run the FastAPI application.
- **HTML, CSS, and JavaScript** for the browser interface.
- **Minimax** for adversarial game-tree search. The AI evaluates terminal positions as a win (`1`), draw (`0`), or loss (`-1`) from its perspective.
- **Python `venv`** for an isolated project environment.

## Run with Git Bash

Install Python 3 and Git Bash. Open Git Bash in the project folder and create the virtual environment:

```bash
python -m venv .venv
```

Activate it in Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

On macOS or Linux, activate it with:

```bash
source .venv/bin/activate
```

Then, on all platforms, install the dependencies and start the application:

```bash
python -m pip install -r requirements.txt
python main.py
```

Open **http://127.0.0.1:8000** in your browser to play. Keep the terminal running while you use the game. Stop the local server with **Ctrl+C**.

For later sessions, open Git Bash in the project folder, activate `.venv` using the command for your operating system, and run `python main.py` again.
