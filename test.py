from engine import minimax, best_move

board = ["X", "X", " ",
         " ", "O", " ",
         " ", " ", " "]

original_board = board.copy()

minimax(board, True)
print(board == original_board)

best_move(board)
print(board == original_board)