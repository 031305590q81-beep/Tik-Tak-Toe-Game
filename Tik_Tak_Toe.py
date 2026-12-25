import random


def print_board(board):
    print()
    for i in range(3):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
        if i < 2:
            print("-----------")
    print()


def check_winner(board, player):
    # Rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    return all(cell != " " for row in board for cell in row)


def get_empty_positions(board):
    return [
        (r, c)
        for r in range(3)
        for c in range(3)
        if board[r][c] == " "
    ]


while True:
    choice = int(input("\nTic-Tac-Toe (You = X, Computer = O)\n1 Start Game\n2 Exit\n"))
    if choice != 1:
        break

    board = [[" " for _ in range(3)] for _ in range(3)]
    user_symbol = "X"
    comp_symbol = "O"
    turn = user_symbol

    while True:
        print_board(board)

        if turn == user_symbol:
            print("Your turn (X)")
            try:
                pos = int(input("Enter position (1-9): "))
            except ValueError:
                print("Please enter a number from 1 to 9.")
                continue

            if pos < 1 or pos > 9:
                print("Invalid position! Choose between 1 and 9.")
                continue

            row = (pos - 1) // 3
            col = (pos - 1) % 3

            if board[row][col] != " ":
                print("Spot already taken! Try another.")
                continue

            board[row][col] = user_symbol

            if check_winner(board, user_symbol):
                print_board(board)
                print("You Win! (X)")
                break
            turn = comp_symbol
        else:
            print("Computer's turn (O)...")
            empty_spots = get_empty_positions(board)
            row, col = random.choice(empty_spots)
            board[row][col] = comp_symbol
            print(f"Computer placed O at position {row * 3 + col + 1}")

            if check_winner(board, comp_symbol):
                print_board(board)
                print("Computer Wins! (O)")
                break
            turn = user_symbol

        if is_board_full(board):
            print_board(board)
            print("Game Draw!")
            break