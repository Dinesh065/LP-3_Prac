def print_board(board):
    for row in board:
        for cell in row:
            print(cell, end=" ")
        print()
    print()

def is_safe(board, row, col, n):
    # Check left side
    for i in range(col):
        if board[row][i] == 1:
            return False
    # Check upper-left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1
    # Check lower-left diagonal
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True

def solve(board, col, n):
    if col >= n:
        print("Solution:")
        print_board(board)
        return True

    for i in range(n):
        if is_safe(board, i, col, n):
            board[i][col] = 1
            if solve(board, col + 1, n):
                return True
            board[i][col] = 0  # backtrack
    return False

n = int(input("Enter number of queens: "))
board = [[0]*n for _ in range(n)]
board[0][0] = 1
print("First Queen placed at (0,0)\n")

if not solve(board, 1, n):
    print("No solution exists.")
