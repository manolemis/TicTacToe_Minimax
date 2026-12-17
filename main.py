"""FastAPI application for the local Tic-Tac-Toe game."""

from pathlib import Path
import secrets

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StrictInt
from starlette.middleware.sessions import SessionMiddleware

from engine import AI, HUMAN, best_move, check_winner, is_draw


BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Tic-Tac-Toe Minimax", version="1.0.0")
app.add_middleware(SessionMiddleware, secret_key=secrets.token_hex(32))
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


def get_game_state(board):
    if check_winner(board, HUMAN):
        status = "human_won"
    elif check_winner(board, AI):
        status = "ai_won"
    elif is_draw(board):
        status = "draw"
    else:
        status = "playing"

    return {"board": board, "status": status}


def load_board(request: Request):
    board = request.session.get("board")
    if not isinstance(board, list) or len(board) != 9:
        board = [" "] * 9
        request.session["board"] = board
    return board


class MoveRequest(BaseModel):
    cell: StrictInt


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "templates" / "index.html")


@app.get("/api/game")
def game_state(request: Request):
    return get_game_state(load_board(request))


@app.post("/api/move")
def play_move(payload: MoveRequest, request: Request):
    cell = payload.cell
    board = load_board(request)
    state = get_game_state(board)

    if state["status"] != "playing":
        raise HTTPException(status_code=409, detail="This game is already over.")
    if not 0 <= cell < 9:
        raise HTTPException(status_code=400, detail="Choose a valid square.")
    if board[cell] != " ":
        raise HTTPException(status_code=400, detail="That square is already occupied.")

    board[cell] = HUMAN
    state = get_game_state(board)
    if state["status"] == "playing":
        ai_cell = best_move(board)
        if ai_cell is not None:
            board[ai_cell] = AI

    request.session["board"] = board
    return get_game_state(board)


@app.post("/api/new")
def new_game(request: Request):
    board = [" "] * 9
    request.session["board"] = board
    return get_game_state(board)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
