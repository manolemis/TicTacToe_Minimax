board = [" " for i in range(9)]

HUMAN = "X"
AI = "O"

def check_winner(board, player):
    winning_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for a, b, c in winning_positions:
        if board[a] == player and board[b] == player and board[c] == player: 
            return True

    return False

def is_board_full(board):
    for cell in board:
        if cell == " ":
            return False

    return True

def is_draw(board):
    if is_board_full(board) and not check_winner(board, HUMAN) and not check_winner(board, AI):
        return True

    return False

def available_moves(board):
    moves = []

    for i in range(9):
        if board[i] == " ":
            moves.append(i)

    return moves

def evaluate(board):
    if check_winner(board, AI):
        return 1

    if check_winner(board, HUMAN):
        return -1

    if is_draw(board):
        return 0

    return None

def minimax(board, is_maximizing):
    score = evaluate(board)

    if score is not None:
        return score

    if is_maximizing:
        best_score = float("-inf")

        for move in available_moves(board):
            board[move] = AI

            score = minimax(board, False)

            board[move] = " "

            best_score = max(best_score, score)

        return best_score
    else:
        best_score = float("inf")

        for move in available_moves(board):
            board[move] = HUMAN

            score = minimax(board, True)

            board[move] = " "

            best_score = min(best_score, score)

        return best_score

def best_move(board):
    best_score = float("-inf")
    best_position = None

    for move in available_moves(board):
        board[move] = AI

        score = minimax(board, False)

        board[move] = " "

        if score > best_score:
            best_score = score
            best_position = move

    return best_position