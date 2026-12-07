import random

board = ["-", "-", "-", "-", "-", "-", "-", "-", "-"]
current_play = "X"
winner = None
game_running = True
vs_computer = False
x_wins = 0
o_wins = 0
ties = 0

RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"


def colour(spot):
    if spot == "X":
        return RED + "X" + RESET
    elif spot == "O":
        return BLUE + "O" + RESET
    else:
        return "-"


def playboard():
    print()
    print(colour(board[0]) + "|" + colour(board[1]) + "|" + colour(board[2]) + "     1|2|3")
    print(colour(board[3]) + "|" + colour(board[4]) + "|" + colour(board[5]) + "     4|5|6")
    print(colour(board[6]) + "|" + colour(board[7]) + "|" + colour(board[8]) + "     7|8|9")
    print()


def turn():
    global current_play
    position = input(f"{current_play}'s turn! Choose a position from 1-9: ")
    if position not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        print("Please type a number from 1-9.")
        turn()
        return
    position = int(position) - 1
    if board[position] == "-":
        board[position] = current_play
    else:
        print("Position already taken. Try again!")
        turn()


def find_winning_spot(player):
    for i in range(9):
        if board[i] == "-":
            board[i] = player
            if check_win():
                board[i] = "-"
                return i
            board[i] = "-"
    return None


def computer_turn():
    print("Computer is thinking...")
    # 1. win if it can
    spot = find_winning_spot("O")
    # 2. otherwise block the player
    if spot is None:
        spot = find_winning_spot("X")
    # 3. otherwise take the middle
    if spot is None and board[4] == "-":
        spot = 4
    # 4. otherwise pick any empty spot
    if spot is None:
        empty_spots = []
        for i in range(9):
            if board[i] == "-":
                empty_spots.append(i)
        spot = random.choice(empty_spots)
    board[spot] = "O"
    print(f"Computer picked {spot + 1}")


def check_win():
    if board[0] == board[1] == board[2] != "-":
        return board[0]
    if board[3] == board[4] == board[5] != "-":
        return board[3]
    if board[6] == board[7] == board[8] != "-":
        return board[6]
    if board[0] == board[3] == board[6] != "-":
        return board[0]
    if board[1] == board[4] == board[7] != "-":
        return board[1]
    if board[2] == board[5] == board[8] != "-":
        return board[2]
    if board[0] == board[4] == board[8] != "-":
        return board[0]
    if board[2] == board[4] == board[6] != "-":
        return board[2]
    return None


def check_tie():
    return "-" not in board


def switch_player():
    global current_play
    current_play = "O" if current_play == "X" else "X"


def show_score():
    print(RED + "X" + RESET + f" wins: {x_wins}   " + BLUE + "O" + RESET + f" wins: {o_wins}   Ties: {ties}")


def playgame():
    global board, current_play, winner, game_running, x_wins, o_wins, ties
    board = ["-", "-", "-", "-", "-", "-", "-", "-", "-"]
    current_play = "X"
    winner = None
    game_running = True

    playboard()
    while game_running:
        if vs_computer and current_play == "O":
            computer_turn()
        else:
            turn()
        playboard()

        winner = check_win()
        if winner:
            print(GREEN + f"{winner} wins!" + RESET)
            if winner == "X":
                x_wins += 1
            else:
                o_wins += 1
            game_running = False
        elif check_tie():
            print("It's a tie!")
            ties += 1
            game_running = False
        else:
            switch_player()
    show_score()


print("=== TIC TAC TOE ===")
mode = input("Type 1 for two players or 2 to play the computer: ")
if mode == "2":
    vs_computer = True
    print("You are X. The computer is O.")

play_again = "y"
while play_again == "y":
    playgame()
    play_again = input("Play again? (y/n): ").lower()

print("Thanks for playing!")
