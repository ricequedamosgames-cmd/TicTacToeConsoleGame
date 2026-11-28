NUM_COLS = 3
NUM_ROWS = 3


def main():
    board = [""] * 9
    current_player = "X"
    game_over = False
    play_again = True

    #play again loop starts
    while play_again:
        # reset game variables
        for index in range(9):
            board[index] = ""

        current_player = "X"
        game_over = False
        display_board(board)

        #this be game loop
        while not game_over:
            raw_input = input(f"Player {current_player}, choose position (1-9): ")
            index = normalize_input(raw_input)

            while not is_valid_move(board, index):
                raw_input = input(
                    "Invalid position entered. This computer will self-destruct. "
                    "Enter a valid position to cancel self-destruct: "
                )
                index = normalize_input(raw_input)

            board[index] = current_player

            display_board(board)

            # test the win condition and decide next step
            if has_player_won(board, current_player):
                print(f"Player {current_player} wins!")
                game_over = True
            elif all_spaces_filled(board):
                print("It's a draw!")
                game_over = True

            

            if not game_over:
                if current_player == "X":
                    current_player = "O"
                else:
                    current_player = "X"
            
        #end game loop
        play_again = show_game_over_screen()
        if not play_again:
            print("This computer will self-destruct.")


def display_board(board):
    for row in range(NUM_ROWS):
        for col in range(NUM_COLS):
            i = row * NUM_COLS + col
            if board[i] == "":
                cell = str(i + 1)
            else:
                cell = board[i]

            # neither branch should create a new line
            print(f" {cell} ", end="")
            if col < NUM_COLS - 1:
                print("|", end="")

        print()  # newLine

        if row < NUM_ROWS - 1:
            print("---+---+---")


def is_valid_move(board, index):
    if index < 0 or index > 8:
        return False

    if board[index] != "":
        return False

    return True


# Checks if the given player has three in a row anywhere on the board.
# Returns True if they won, False if not.
def has_player_won(board, player):
    # The 8 ways to win, each written as three board indexes
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),             # diagonals
    ]

    # Go through each winning line
    for a, b, c in lines:
        # If all three cells in this line belong to the player, they win
        if board[a] == player and board[b] == player and board[c] == player:
            return True

    # No line was all the player's, so no win
    return False


def all_spaces_filled(board):
    for i in range(9):
        if board[i] == "":
            return False
    return True


# Converts the player's typed position (1-9) into a board index (0-8).
# Anything that isn't a whole number becomes -1, which is_valid_move rejects.
def normalize_input(raw_input):
    try:
        pos = int(raw_input.strip())
    except ValueError:
        pos = 0  # is_valid_move will reject it

    i = pos - 1
    return i


def show_game_over_screen() -> bool:
    player_input: str = input("Want to play again? (y/n): ")
    if player_input.strip().lower().startswith("y"):
        return True
    return False
if __name__ == "__main__":
    main()
