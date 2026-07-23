import math

# Board representation: 3x3 grid initialized with empty spaces
board = [' ' for _ in range(9)]

HUMAN = 'O'
AI = 'X'


def print_board():
    """Prints the current state of the board."""
    print("\n")
    for row in [board[i * 3:(i + 1) * 3] for i in range(3)]:
        print('| ' + ' | '.join(row) + ' |')
    print("\n")


def print_board_positions():
    """Shows position numbers (1-9) to guide the human player."""
    print("\nPosition Board Layout:")
    print("| 1 | 2 | 3 |")
    print("| 4 | 5 | 6 |")
    print("| 7 | 8 | 9 |")
    print("\n" + "=" * 20)


def available_moves(b):
    """Returns list of available indices (0-8)."""
    return [i for i, spot in enumerate(b) if spot == ' ']


def check_winner(b, player):
    """Checks if the given player has won."""
    win_conditions = [
        # Horizontal
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        # Vertical
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        # Diagonal
        [0, 4, 8], [2, 4, 6]
    ]
    for condition in win_conditions:
        if all(b[i] == player for i in condition):
            return True
    return False


def is_game_over(b):
    """Checks if anyone won or if it's a draw."""
    return check_winner(b, HUMAN) or check_winner(b, AI) or len(available_moves(b)) == 0


def minimax(b, depth, alpha, beta, is_maximizing):
    """
    Minimax algorithm enhanced with Alpha-Beta Pruning.
    Returns optimal score for the current board state.
    """
    # Base cases / Terminal states
    if check_winner(b, AI):
        return 10 - depth  # Prefer faster wins
    if check_winner(b, HUMAN):
        return depth - 10  # Prefer slower losses if unavoidable
    if len(available_moves(b)) == 0:
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for move in available_moves(b):
            b[move] = AI
            eval_score = minimax(b, depth + 1, alpha, beta, False)
            b[move] = ' '
            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, max_eval)
            if beta <= alpha:
                break  # Beta Pruning
        return max_eval
    else:
        min_eval = math.inf
        for move in available_moves(b):
            b[move] = HUMAN
            eval_score = minimax(b, depth + 1, alpha, beta, True)
            b[move] = ' '
            min_eval = min(min_eval, eval_score)
            beta = min(beta, min_eval)
            if beta <= alpha:
                break  # Alpha Pruning
        return min_eval


def best_move():
    """Finds the best possible move for the AI."""
    best_score = -math.inf
    move_to_make = None

    for move in available_moves(board):
        board[move] = AI
        score = minimax(board, 0, -math.inf, math.inf, False)
        board[move] = ' '

        if score > best_score:
            best_score = score
            move_to_make = move

    return move_to_make


def play_game():
    """Main game loop."""
    print("Welcome to Tic-Tac-Toe AI!")
    print("You are 'O' and the AI is 'X'.")
    print_board_positions()

    # Ask who goes first
    first = input("Do you want to go first? (y/n): ").strip().lower()
    human_turn = first == 'y'

    print_board()

    while not is_game_over(board):
        if human_turn:
            # Human's move
            try:
                position = int(input("Choose position (1-9): ")) - 1
                if position not in available_moves(board):
                    print("Invalid move! Position is either taken or out of range.")
                    continue
                board[position] = HUMAN
                human_turn = False
            except ValueError:
                print("Please enter a valid number between 1 and 9.")
                continue
        else:
            # AI's move
            print("AI is making a move...")
            ai_position = best_move()
            board[ai_position] = AI
            human_turn = True

        print_board()

    # Game Result
    if check_winner(board, HUMAN):
        print("Congratulations! You won!")
    elif check_winner(board, AI):
        print("AI wins! Better luck next time.")
    else:
        print("It's a draw!")


if __name__ == '__main__':
    play_game()
