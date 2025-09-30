print('Welcome to Tic Tac Toe game. I hope you have fun)')

# the board
board = """
     |   |   
  ---+---+---
     |   |   
  ---+---+---
     |   |   
    """

# eg board for finding indexes
eg_board = """
   7 | 8 | 9 
  ---+---+---
   4 | 5 | 6 
  ---+---+---
   1 | 2 | 3 
    """

position_index = {
    '1': eg_board.index('1'),
    '2': eg_board.index('2'),
    '3': eg_board.index('3'),
    '4': eg_board.index('4'),
    '5': eg_board.index('5'),
    '6': eg_board.index('6'),
    '7': eg_board.index('7'),
    '8': eg_board.index('8'),
    '9': eg_board.index('9')
}


def checker():
    winner = None
    if board[position_index['1']]==board[position_index['4']]==board[position_index['7']]!=' ':
        winner = board[position_index['1']]
    elif board[position_index['2']] == board[position_index['5']] == board[position_index['8']] != ' ':
        winner = board[position_index['2']]
    elif board[position_index['3']] == board[position_index['6']] == board[position_index['9']] != ' ':
        winner = board[position_index['3']]
    elif board[position_index['1']] == board[position_index['2']] == board[position_index['3']] != ' ':
        winner = board[position_index['1']]
    elif board[position_index['4']] == board[position_index['5']] == board[position_index['6']] != ' ':
        winner = board[position_index['4']]
    elif board[position_index['7']] == board[position_index['8']] == board[position_index['9']] != ' ':
        winner = board[position_index['7']]
    elif board[position_index['1']] == board[position_index['5']] == board[position_index['9']] != ' ':
        winner = board[position_index['1']]
    elif board[position_index['3']] == board[position_index['5']] == board[position_index['7']] != ' ':
        winner = board[position_index['3']]
    return winner

print(eg_board)
counter = 0
condition = True
while condition:

    while True:
        user = input('Enter the position number of your choice(1-9): ')
        if user.isdigit() and 1<=int(user)<=9:
            break
        else:
            print('Enter only 1-9 numbers!')
        print(counter)

    user_index = 0
    for i in position_index:
        if i==user:
            user_index = position_index[i]

    board_lst = list(board)
    if counter%2==0:
        board_lst[user_index] = 'X'
    else:
        board_lst[user_index] = 'O'
    counter+=1
    board = ''.join(board_lst)
    print(board)

    if checker():
        print(f'The winner is {checker()}!')

        while True:
            wanna_continue = input('Do you want to continue?(type yes/no): ').lower()
            if wanna_continue == 'yes':
                board = "     |   |   \n  ---+---+---\n     |   |   \n  ---+---+---\n     |   |   "
                counter = 0
                break
            elif wanna_continue == 'no':
                condition = False
                break
            else:
                print('Enter only yes/no!')

    elif counter==9:
        print("It's a draw dude!")

        while True:
            wanna_continue = input('Do you want to continue?(type yes/no): ').lower()
            if wanna_continue == 'yes':
                board = "     |   |   \n  ---+---+---\n     |   |   \n  ---+---+---\n     |   |   "
                counter = 0
                break
            elif wanna_continue == 'no':
                condition = False
                break
            else:
                print('Enter only yes/no!')









