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

    """
    while True:
        try:
            user_input = int(input("Enter an integer between 1-9: "))
            print("You entered:", user_input)

            while user_input not in possible_coord:
                user_input = int(input("Enter an integer between 1-9: "))
            break

        except ValueError:
            print("Invalid input! Please enter a valid integer.")
    """

    while True:
        user_input = input("Enter an integer between 1-9: ")
        if user_input.isdigit() and int(user_input) in possible_coord:
            break
    
    return int(user_input)

def play():
    global board
    i = 9

    while i > 0:
        square_num = user_choice()
        if i % 2 == 0:
            mark = 'O'
        else: 
            mark = 'X'

        put_in_board(board, mark, square_num)
        print_board_and_legend(board) 
        print("\n\n")
        i -= 1

    
if __name__ == '__main__':
    board = make_empty_board()
    print_board_and_legend(board)    
    print("\n\n")
    
    play()
    
    # print_board_and_legend(board) 

    # print(coord(9))
    # print(put_in_board(board, 'X', 9))
    # user_choice()
    # play()
