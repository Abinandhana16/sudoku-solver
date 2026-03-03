def display(grid):
    print("\n🟢 SOLVED SUDOKU GRID 🟢")
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")

        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")

            print(grid[i][j], end=" ")

        print()


def get_empty_cell(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None


def valid_move(grid, row, col, number):
    # Row check
    if any(grid[row][x] == number for x in range(9)):
        return False

    # Column check
    if any(grid[x][col] == number for x in range(9)):
        return False

    # Box check
    box_row = row - row % 3
    box_col = col - col % 3

    for i in range(3):
        for j in range(3):
            if grid[box_row + i][box_col + j] == number:
                return False

    return True


def solve(grid):
    empty = get_empty_cell(grid)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if valid_move(grid, row, col, num):
            grid[row][col] = num

            if solve(grid):
                return True

            grid[row][col] = 0  # backtrack

    return False


# ================= MAIN =================

print("🌙 DARK MODE SUDOKU SOLVER 🌙")
print("Enter the Sudoku grid (use 0 for empty cells):\n")

board = []

for i in range(9):
    while True:
        row_input = input(f"Enter row {i+1} (9 numbers separated by space): ").split()
        if len(row_input) == 9:
            board.append([int(num) for num in row_input])
            break
        else:
            print("Please enter exactly 9 numbers.")

if solve(board):
    display(board)
else:
    print("No solution exists for this Sudoku.")