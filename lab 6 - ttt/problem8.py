'''
 X | O | X
---+---+---
 O | O | X    
---+---+---
   | X | 
'''

import random


def print_board_and_legend(board):
    for i in range(3):
        line1 = " " +  board[i][0] + " | " + board[i][1] + " | " +  board[i][2]
        line2 = "  " + str(3*i+1)  + " | " + str(3*i+2)  + " | " +  str(3*i+3) 
        print(line1 + " "*5 + line2)
        if i < 2:
            print("---+---+---" + " "*5 + "---+---+---")
        
        
def make_empty_board():
    board = []
    for i in range(3):
        board.append([" "]*3)
    return board
    
def coord(square_num):
    row_coord = (square_num - 1) //3
    column_coord = square_num % 3 - 1
    return [row_coord, column_coord]

def put_in_board(board, mark, square_num):
    coordinate = coord(square_num)
    board[coordinate[0]][coordinate[1]] = mark
    return board

def user_choice():
    possible_coord = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    while True:
        user_input = input("Enter an integer between 1-9: ")
        if user_input.isdigit() and int(user_input) in possible_coord:
            break
    
    return int(user_input)

def play():
    global board
    i = 9

    while i > 0:
        if i % 2 == 0:
            mark = 'O'
            make_random_move(board, mark)
            print_board_and_legend(board)
            if is_win(board, mark):
                break

        else: 
            mark = 'X'
            square_num = user_choice()
            put_in_board(board, mark, square_num)
            print_board_and_legend(board)
            if is_win(board, mark):
                break

        print("\n\n")
        i -= 1
    

def get_free_squares(board):
    global free_square_coord

    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == " ":
                free_square_coord.append([i, j])
    
    return free_square_coord

def make_random_move(board, mark): 
    n = len(free_square_coord)
    random_list_num = int(n * random.random())
    coord_input = free_square_coord[random_list_num] # another list containing coordinates
    board[coord_input[0]][coord_input[1]] = mark

def is_row_all_marks(board, row_i, mark):
    for i in board[row_i]:
        if i != mark:
            return False
    return True

def is_col_all_marks(board, col_i, mark):
    for i in range(len(board)): # the lenth of the board -- row
        if board[i][col_i] != mark:
            return False
    return True 

def is_diag_1_all_marks(board, mark):
    for i in range(3):
        if board[i][i] != mark:
            return False
    return True

def is_diag_2_all_marks(board, mark):
    for i in range(3):
        if board[i][-(i+1)] != mark:
            return False
    return True

def is_win(board, mark):
    if is_diag_1_all_marks(board, mark) or is_diag_2_all_marks(board, mark):
        return True
    for i in range(3):
        if is_col_all_marks(board, i, mark) or is_row_all_marks(board, i, mark):
            return True
    return False

def computer():
    n = len(free_square_coord)
    for i in range(n):
        coord_input = free_square_coord[i] # another list containing coordinates
        board[coord_input[0]][coord_input[1]] = 'O'
        if is_win(board, 'O'):
            break
        else:
            board[coord_input[0]][coord_input[1]] = ' '
    make_random_move(board, 'O')


if __name__ == '__main__':
    board = make_empty_board()
    free_square_coord = []
    # print(board)
    print_board_and_legend(board)    
    print("\n\n")
    
    print(get_free_squares(board))

    # board = [["X", " ", "X"],
    #          [" ", "X", " "],
    #          [" ", " ", " "]]
    # print(is_win(board, 'X'))
    
    play()

