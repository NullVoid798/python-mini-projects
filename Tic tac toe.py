board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

print(" 1 | 2 | 3  \n --------- \n 4 | 5 | 6 \n --------- \n 7 | 8 | 9 \n --------- ")

current_player = "X"

def print_board():
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])

while True:

    print_board()

    position = int(input(current_player + ", Choose a position (1-9): "))

    while position < 1 or position > 9:

        print("You can only choose from 1 to 9")

        position = int(input(current_player + ", Choose a position (1-9): "))

    while board[position - 1] != " ":

        print("Choose another position because that position has already taken")
        position = int(input(current_player + ", Choose a position (1-9): "))

    
    board[position - 1] = current_player
    
    if board[0] == board[1] == board[2] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[3] == board[4] == board[5] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[6] == board[7] == board[8] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break
    
    if board[0] == board[4] == board[8] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[2] == board[4] == board[6] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[0] == board[3] == board[6] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[1] == board[4] == board[7] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break

    if board[2] == board[5] == board[8] != " ":
        print(" The game has been won by", current_player)
        print_board()
        break
    if " " not in board:
            print("That's a draw")
            print_board()
            break
    
    if current_player == "X":
        current_player = "O"

    else:
        current_player = "X"