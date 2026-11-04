
def calculate_cost(board):
    n = len(board)
    conflicts = 0

    for col1 in range(n):
        for col2 in range(col1 + 1, n):
            if board[col1] == board[col2]:
                conflicts += 1
            elif abs(board[col1] - board[col2]) == abs(col1 - col2):
                conflicts += 1
    return conflicts


def hill_climbing(n):
    # Initial configuration: one queen per column
    board = [0 for _ in range(n)]

    while True:
        current_cost = calculate_cost(board)

        print("Board:", board, "Cost:", current_cost)

        if current_cost == 0:
            print("Solution found!")
            return board

        best_board = board[:]
        best_cost = current_cost

        # Generate all neighboring states
        for col in range(n):
            original_row = board[col]

            for row in range(n):
                if row == original_row:
                    continue

                neighbor = board[:]
                neighbor[col] = row

                cost = calculate_cost(neighbor)

                if cost < best_cost:
                    best_cost = cost
                    best_board = neighbor

        # No better neighbor exists
        if best_cost >= current_cost:
            print("Local minimum reached. No better neighbor.")
            return None

        board = best_board


n = int(input("Enter N: "))
solution = hill_climbing(n)

if solution is not None:
    print("Final configuration:", solution)
