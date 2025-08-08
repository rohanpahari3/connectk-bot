import random
import copy

my_id = None
opponent_id = None
connect_k = None
rows = None
cols = None

def init(isFirst, k):
    global my_id, opponent_id, connect_k
    my_id = 1 if isFirst else 2
    opponent_id = 2 if isFirst else 1
    connect_k = k

def next_move(board):
    global rows, cols
    rows = len(board)
    cols = len(board[0])

    valid_columns = get_valid_columns(board)

    # 1. Try to win
    for col in valid_columns:
        temp_board = simulate_move(board, col, my_id)
        if check_win(temp_board, my_id):
            return col

    # 2. Block opponent's winning move
    for col in valid_columns:
        temp_board = simulate_move(board, col, opponent_id)
        if check_win(temp_board, opponent_id):
            return col

    # 3. Else, play random valid column
    return random.choice(valid_columns)

# ---------- Helpers ----------

def get_valid_columns(board):
    return [c for c in range(cols) if board[0][c] == 0]

def simulate_move(board, col, player):
    temp_board = copy.deepcopy(board)
    for r in reversed(range(rows)):
        if temp_board[r][col] == 0:
            temp_board[r][col] = player
            break
    return temp_board

def check_win(board, player):
    # Horizontal
    for r in range(rows):
        for c in range(cols - connect_k + 1):
            if all(board[r][c + i] == player for i in range(connect_k)):
                return True

    # Vertical
    for c in range(cols):
        for r in range(rows - connect_k + 1):
            if all(board[r + i][c] == player for i in range(connect_k)):
                return True

    # Diagonal \
    for r in range(rows - connect_k + 1):
        for c in range(cols - connect_k + 1):
            if all(board[r + i][c + i] == player for i in range(connect_k)):
                return True

    # Diagonal /
    for r in range(connect_k - 1, rows):
        for c in range(cols - connect_k + 1):
            if all(board[r - i][c + i] == player for i in range(connect_k)):
                return True

    return False
