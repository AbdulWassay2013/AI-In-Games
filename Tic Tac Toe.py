import random
from colorama import init,Fore,Style
init(autoreset = True)
def display_board(board):
    print()
    def colored(cell):
        if cell == "X":
            return Fore.RED+cell
        elif cell == "O":
            return Fore.BLUE+cell
        else:
            return Fore.YELLOW+cell
    print(" "+colored(board[0])+" | "+colored(board[1])+" | "+colored(board[2]))
    print(Fore.CYAN+"----------")
    print(" "+colored(board[3])+" | "+colored(board[4])+" | "+colored(board[5]))
    print(Fore.CYAN+"----------")
    print(" "+colored(board[6])+" | "+colored(board[7])+" | "+colored(board[8]))
    print()
def player_choice():
    symbol = ""
    while symbol not in ["X","O"]:
        symbol = input(Fore.GREEN+"Do You Want X or O").upper()
    if symbol == "X":
        return ("X","O")
    else:
         return ("O","X")
def player_move(board,symbol):
    move =- 1
    while move not in range(1,10)or not board[move - 1].isdigit():
        try:
            move = int(input("Enter Your Move(1-9) "))
            if move not in range(1,10) or not board[move - 1].isdigit():
                print("Invalid Move")
        except ValueError:
            print("Enter A Number Between 1 And 9")
    board[move-1] = symbol
def ai_move(board,ai_symbol,player_symbol):
    for  i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = ai_symbol
            if check_win(board_copy,ai_symbol):
                board[i] = ai_symbol
                return
    for  i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = player_symbol
            if check_win(board_copy,player_symbol):
                board[i] = ai_symbol
                return
    possible_moves = [i for i in range(9)if board[i].isdigit()]
    move = random.choice(possible_moves)
    board[move] = ai_symbol
def check_win(board,symbol):
    win_condition = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for c in win_condition:
        if board[c[0]] == board[c[1]] == board[c[2]] == symbol:
            return True
    return False
def check_full(board):
    return all(not spot.isdigit()for spot in board)
def tic_tac_toe():
    print("Welcome To Tic Tac Toe")
    player_name = input(Fore.GREEN+"Enter Your Name")
    while True:
        board = ["1","2","3","4","5","6","7","8","9"]
        player_symbol,ai_symbol = player_choice()
        turn = "player"
        game_on = True
        while game_on:
            display_board(board)
            if turn == "player":
                player_move(board,player_symbol)
                if check_win(board,player_symbol):
                    display_board(board)
                    print("Congratulations "+player_name+" You Have Won The game")
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's A Tie")
                        break
                    else:
                        turn = "AI"
            else:
                ai_move(board,ai_symbol,player_symbol)
                if check_win(board,ai_symbol):
                    display_board(board)
                    print("AI Has Won The Game")
                    game_won = False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's A Tie")
                        break
                    else:
                        turn = "player"
        player_again = input("Do You Want To Play Again Yes Or No. ").lower()
        if player_again != "yes":
            print("Thank You for Playing")
            break
if __name__ == "__main__":
    tic_tac_toe()