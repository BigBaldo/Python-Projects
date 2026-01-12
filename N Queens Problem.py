def dfs_n_queens(n):

    if n < 1:
        return []

    all_solutions = []

    board = [-1] * n

    def is_safe(row, col):

        for i in range(row):
            if board[i] == col:
                return False

            if abs(board[i] - col) == abs(i - row):
                return False

        return True

    def dfs(current_row):

        if current_row == n:
            all_solutions.append(board.copy())
            return

        for col in range(n):
            if is_safe(current_row, col):
                board[current_row] = col
                dfs(current_row + 1)

    dfs(0)
    return all_solutions

