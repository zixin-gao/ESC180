"""Gomoku starter code
You should complete every incomplete function,
and add more functions and variables as needed.

Note that incomplete functions have 'pass' as the first statement:
pass is a Python keyword; it is a statement that does nothing.
This is a placeholder that you should remove once you modify the function.

Author(s): Michael Guerzhoy with tests contributed by Siavash Kazemian.  Last modified: Nov. 1, 2023
"""

def is_empty(board):
    """
    parameter: board
    returns: True if no stones on the board
    """
    for row in board:
        for cell in row:
            if cell != " ":
                return False
    return True
    
def is_bounded(board, y_end, x_end, length, d_y, d_x):
    """
    takes in the sequence which ends at location (y_end, x_end)
    returns open, semiopen, and closed for this sequence
    """
    left_right = [1, 1] # [left_status, right_status]
    # 1 means open, 0 means closed, default sets to open on both sides

    # calculate the left neighbor coords
    left_neighbor_coord_y = y_end - length * d_y
    left_neighbor_coord_x = x_end - length * d_x 

    # calculate the right neighbor coords
    right_neighbor_coord_y = y_end + d_y
    right_neighbor_coord_x = x_end + d_x

    # get board size for boundary checks
    max_index = len(board) - 1

    # color = board[y_end][x_end]

    # test left case
    if (left_neighbor_coord_x > max_index or left_neighbor_coord_x < 0 or left_neighbor_coord_y > max_index or left_neighbor_coord_y < 0):  
        # if left neighbor is bounded by the board
        left_right[0] = 0    # set the left case to 0 -- which means closed
    elif board[left_neighbor_coord_y][left_neighbor_coord_x] != " ":  # if left neightbour is not empty
        left_right[0] = 0  # sets the left case to 0
    
    # test right case
    if (right_neighbor_coord_x > max_index or right_neighbor_coord_x < 0 or right_neighbor_coord_y > max_index or right_neighbor_coord_y < 0):
        # if right neighbor is bounded by the board
        left_right[1] = 0   # set the right case to 0 -- which means closed
    elif board[right_neighbor_coord_y][right_neighbor_coord_x] != " ":
        left_right[1] = 0
    
    # returns
    if left_right == [1, 1]:
        return "OPEN"
    elif left_right == [0, 0]:
        return "CLOSED"
    else:
        return "SEMIOPEN"
    
def detect_row(board, col, y_start, x_start, length, d_y, d_x):
    """
    Analyses row R that starts at (y_start, x_start) and goes in the direction (d_y, d_x)
    row can be horizontal, vertical, diagonal1, diagonal2
    returns a tuple (# of open, # of semiopen) for sequence of colour col and length l
    """
    open_seq_count = 0
    semi_open_seq_count = 0

    y_current = y_start
    x_current = x_start

    # get out of bound index
    max_index = len(board) - 1

    # find the out of bound coord, so when current hits these, the loop stops
    # first initalize the out_of_bound coords
    y_out_of_bound = y_start 
    x_out_of_bound = x_start 
    while y_out_of_bound <= max_index and y_out_of_bound >= 0 and x_out_of_bound <= max_index and x_out_of_bound >= 0:
        y_out_of_bound += d_y
        x_out_of_bound += d_x

    while y_current != y_out_of_bound or x_current != x_out_of_bound:
        if board[y_current][x_current] != col:
            # if the grid does not have the same color as the expected, nothing to test 
            y_current += d_y
            x_current += d_x
        else:
            s_length, s_end_y, s_end_x = length_of_sequence(board, y_out_of_bound, x_out_of_bound, y_current, x_current, d_y, d_x, col)
            if s_length == length: 
                # color and length both match what we are looking for, now test if its open or semi open
                # update the count if it is open/semiopen
                if is_bounded(board, s_end_y, s_end_x, s_length, d_y, d_x) == "OPEN":
                    open_seq_count += 1
                elif is_bounded(board, s_end_y, s_end_x, s_length, d_y, d_x) == "SEMIOPEN":
                    semi_open_seq_count += 1
            
            # now update the current x and y coords to the one after the sequence end coords
            y_current = s_end_y + d_y
            x_current = s_end_x + d_x

    return open_seq_count, semi_open_seq_count

def length_of_sequence(board, y_out_of_bound, x_out_of_bound, s_start_y, s_start_x, d_y, d_x, col):
    """
    takes in the board, starting position of the seqeuence, dy, dx, the color, and the out of bound coords
    returns the length of the sequence, the x y coord of the last box in the sequence
    """

    s_current_y = s_start_y
    s_current_x = s_start_x
    s_length = 0

    while s_current_y != y_out_of_bound or s_current_x != x_out_of_bound:
        if board[s_current_y][s_current_x] != col:
            # breaks out of the loop if the current grid does not have the goal color
            break
        
        # the current one does have the goal color, now update the coords for next check
        # also updates the length of the grid
        s_current_y += d_y
        s_current_x += d_x
        s_length += 1
    
    # now update the s_end_y and s_end_x
    s_end_y = s_current_y - d_y
    s_end_x = s_current_x - d_x

    return s_length, s_end_y, s_end_x
    
def detect_rows(board, col, length):
    """
    parameters: goal sequence with color col and length
    returns a tuple - open sequence count on the entire board and semi open seq count on the entire board
    """
    # determine the max_index
    board_size = len(board)

    # # have to change this is different sized board
    # sequence_starts = {
    #     (0, 1): [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],       # Horizontal sequences
    #     (1, 0): [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)],       # Vertical sequences
    #     (1, 1): [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],       # Diagonal (upper-left to lower-right)
    #     (1, -1): [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7)]       # Diagonal (upper-right to lower-left)
    # }

    sequence_starts = {
        (0, 1): [(i, 0) for i in range(board_size)],       # Horizontal sequences
        (1, 0): [(0, j) for j in range(board_size)],       # Vertical sequences
        (1, 1): [(0, j) for j in range(board_size)] + [(i, 0) for i in range(board_size)],       # Diagonal (upper-left to lower-right)
        (1, -1): [(0, j) for j in range(board_size)] + [(i, board_size-1) for i in range(board_size)]       # Diagonal (upper-right to lower-left)
    }


    open_seq_count, semi_open_seq_count = 0, 0

    for direction, start_positions in sequence_starts.items():
        d_y, d_x = direction
        for y_start, x_start in start_positions: 
            delta_open_seq, delta_semi_open_seq = detect_row(board, col, y_start, x_start, length, d_y, d_x)
            open_seq_count += delta_open_seq
            semi_open_seq_count += delta_semi_open_seq

    return open_seq_count, semi_open_seq_count

def search_max(board):
    """
    returns the max score location (y, x)
    contents of the board must be the same as before using this function
    """
    # initialize max score and coords that give the max score
    currennt_max_score = -1000000000000000000000000000
    move_y, move_x = -1, -1

    for y_coord in range(len(board)):
        for x_coord in range(len(board)):
            # only tries out putting black when the block is empty
            if board[y_coord][x_coord] == " ":
                # sets the block to black
                board[y_coord][x_coord] = "b"
                cur_score = score(board)

                if cur_score >= currennt_max_score:
                    currennt_max_score = cur_score
                    move_y, move_x = y_coord, x_coord

                # return the board to its original state
                board[y_coord][x_coord] = " "
                
    return move_y, move_x
    
def score(board):
    MAX_SCORE = 100000
    
    open_b = {}
    semi_open_b = {}
    open_w = {}
    semi_open_w = {}
    
    for i in range(2, 6):
        open_b[i], semi_open_b[i] = detect_rows(board, "b", i)
        open_w[i], semi_open_w[i] = detect_rows(board, "w", i)
        
    
    if open_b[5] >= 1 or semi_open_b[5] >= 1:
        return MAX_SCORE
    
    elif open_w[5] >= 1 or semi_open_w[5] >= 1:
        return -MAX_SCORE
        
    return (-10000 * (open_w[4] + semi_open_w[4])+ 
            500  * open_b[4]                     + 
            50   * semi_open_b[4]                + 
            -100  * open_w[3]                    + 
            -30   * semi_open_w[3]               + 
            50   * open_b[3]                     + 
            10   * semi_open_b[3]                +  
            open_b[2] + semi_open_b[2] - open_w[2] - semi_open_w[2])

def is_win(board):
    """
    Determines the current status of the game.
    Returns one of ["White won", "Black won", "Draw", "Continue playing"].
    """
    # Check for a win for both players
    for col in ['w', 'b']:
        if is_win_for_player(board, col):
            return "White won" if col == 'w' else "Black won"
    
    # Check for a draw
    if is_full(board):
        return "Draw"
    
    # Game is still ongoing
    return "Continue playing"

def is_win_for_player(board, col):
    """
    Checks if the player with color 'col' has a winning sequence on the board.
    Returns True if the player has won, False otherwise.
    """
    board_size = len(board)
    # Directions to check: (d_y, d_x)
    directions = [
        (0, 1),   # Horizontal
        (1, 0),   # Vertical
        (1, 1),   # Diagonal (down-right)
        (1, -1)   # Diagonal (down-left)
    ]
    
    for y in range(board_size):
        for x in range(board_size):
            if board[y][x] == col:
                for d_y, d_x in directions:
                    if check_sequence(board, y, x, col, d_y, d_x):
                        return True
    return False

def check_sequence(board, y_start, x_start, col, d_y, d_x):
    """
    Checks if there is a winning sequence starting from (y_start, x_start) in the direction (d_y, d_x).
    Returns True if a winning sequence is found, False otherwise.
    """
    board_size = len(board)
    length = 1  # Start with length 1 (the starting stone)
    y, x = y_start, x_start
    
    for i in range(4):  # Need 5 stones in total, already have 1
        y += d_y
        x += d_x
        if 0 <= y < board_size and 0 <= x < board_size and board[y][x] == col:
            length += 1
        else:
            break

    if length == 5:
        # Ensure it's not part of a longer sequence
        prev_y = y_start - d_y
        prev_x = x_start - d_x
        next_y = y + d_y
        next_x = x + d_x
        
        prev_in_bounds = 0 <= prev_y < board_size and 0 <= prev_x < board_size
        next_in_bounds = 0 <= next_y < board_size and 0 <= next_x < board_size
        
        prev_cell = board[prev_y][prev_x] if prev_in_bounds else None
        next_cell = board[next_y][next_x] if next_in_bounds else None
        
        if prev_cell != col and next_cell != col:
            return True
    return False

def is_full(board):
    """
    parameter: board
    returns: True if board is full
    """
    for row in board:
        for cell in row:
            if cell == " ":
                return False
    return True



def print_board(board):
    
    s = "*"
    for i in range(len(board[0])-1):
        s += str(i%10) + "|"
    s += str((len(board[0])-1)%10)
    s += "*\n"
    
    for i in range(len(board)):
        s += str(i%10)
        for j in range(len(board[0])-1):
            s += str(board[i][j]) + "|"
        s += str(board[i][len(board[0])-1]) 
    
        s += "*\n"
    s += (len(board[0])*2 + 1)*"*"
    
    print(s)
    
def make_empty_board(sz):
    board = []
    for i in range(sz):
        board.append([" "]*sz)
    return board
                
def analysis(board):
    for c, full_name in [["b", "Black"], ["w", "White"]]:
        print("%s stones" % (full_name))
        for i in range(2, 6):
            open, semi_open = detect_rows(board, c, i);
            print("Open rows of length %d: %d" % (i, open))
            print("Semi-open rows of length %d: %d" % (i, semi_open))
        
def play_gomoku(board_size):
    board = make_empty_board(board_size)
    board_height = len(board)
    board_width = len(board[0])
    
    while True:
        print_board(board)
        if is_empty(board):
            move_y = board_height // 2
            move_x = board_width // 2
        else:
            move_y, move_x = search_max(board)
            
        print("Computer move: (%d, %d)" % (move_y, move_x))
        board[move_y][move_x] = "b"
        print_board(board)
        analysis(board)
        
        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res

        
        print("Your move:")
        move_y = int(input("y coord: "))
        move_x = int(input("x coord: "))
        board[move_y][move_x] = "w"
        print_board(board)
        analysis(board)
        
        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res

def put_seq_on_board(board, y, x, d_y, d_x, length, col):
    for i in range(length):
        board[y][x] = col        
        y += d_y
        x += d_x




def test_is_empty():
    board  = make_empty_board(8)
    if is_empty(board):
        print("TEST CASE for is_empty PASSED")
    else:
        print("TEST CASE for is_empty FAILED")

def test_is_bounded():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    
    y_end = 3
    x_end = 5

    if is_bounded(board, y_end, x_end, length, d_y, d_x) == 'OPEN':
        print("TEST CASE for is_bounded PASSED")
    else:
        print("TEST CASE for is_bounded FAILED")

def test_detect_row():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_row(board, "w", 0,x,length,d_y,d_x) == (1,0):
        print("TEST CASE for detect_row PASSED")
    else:
        print("TEST CASE for detect_row FAILED")

def test_detect_rows():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_rows(board, col,length) == (1,0):
        print("TEST CASE for detect_rows PASSED")
    else:
        print("TEST CASE for detect_rows FAILED")

def test_search_max():
    board = make_empty_board(8)
    x = 5; y = 0; d_x = 0; d_y = 1; length = 4; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    x = 6; y = 0; d_x = 0; d_y = 1; length = 4; col = 'b'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    print_board(board)
    if search_max(board) == (4,6):
        print("TEST CASE for search_max PASSED")
    else:
        print("TEST CASE for search_max FAILED")

def easy_testset_for_main_functions():
    test_is_empty()
    test_is_bounded()
    test_detect_row()
    test_detect_rows()
    test_search_max()

def some_tests():
    board = make_empty_board(8)

    board[0][5] = "w"
    board[0][6] = "b"
    y = 5; x = 2; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #       *0|1|2|3|4|5|6|7*
    #       0 | | | | |w|b| *
    #       1 | | | | | | | *
    #       2 | | | | | | | *
    #       3 | | | | | | | *
    #       4 | | | | | | | *
    #       5 | |w| | | | | *
    #       6 | |w| | | | | *
    #       7 | |w| | | | | *
    #       *****************
    #       Black stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 0
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    #       White stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 1
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    
    y = 3; x = 5; d_x = -1; d_y = 1; length = 2
    
    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)
    
    # Expected output:
    #        *0|1|2|3|4|5|6|7*
    #        0 | | | | |w|b| *
    #        1 | | | | | | | *
    #        2 | | | | | | | *
    #        3 | | | | |b| | *
    #        4 | | | |b| | | *
    #        5 | |w| | | | | *
    #        6 | |w| | | | | *
    #        7 | |w| | | | | *
    #        *****************
    #
    #         Black stones:
    #         Open rows of length 2: 1
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 0
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #         White stones:
    #         Open rows of length 2: 0
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 1
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #     
    
    y = 5; x = 3; d_x = -1; d_y = 1; length = 1
    put_seq_on_board(board, y, x, d_y, d_x, length, "b");
    print_board(board);
    analysis(board);
    
    #        Expected output:
    #           *0|1|2|3|4|5|6|7*
    #           0 | | | | |w|b| *
    #           1 | | | | | | | *
    #           2 | | | | | | | *
    #           3 | | | | |b| | *
    #           4 | | | |b| | | *
    #           5 | |w|b| | | | *
    #           6 | |w| | | | | *
    #           7 | |w| | | | | *
    #           *****************
    #        
    #        
    #        Black stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0
    #        White stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0


  
            
if __name__ == '__main__':
    # test_is_empty() # passed
    # test_is_bounded() # passed
    # test_detect_row() # passed
    # test_detect_rows() # passed
    # test_search_max() # passed
    # some_tests() # passed
    # play_gomoku(8)


    
    


    # Create the board
    board = make_empty_board(8)

    # Place the stones as per your diagram

    # Row 0, Column 0: 'w'
    board[0][0] = 'w'

    # Row 1, Column 0: 'w'
    board[1][0] = 'w'

    # Row 2, Column 0: 'w'
    board[2][0] = 'w'

    # # Row 2, Column 4: 'w'
    # board[2][4] = 'w'

    # Row 3, Columns 0, 1, 3: 'w'; Column 4: 'b'
    board[3][0] = 'w'
    board[3][1] = 'w'
    board[3][3] = 'w'
    board[3][4] = 'b'

    # Row 4, Columns 0, 4: 'b'
    board[4][0] = 'b'
    board[4][4] = 'b'

    # Row 5, Columns 4, 5: 'b'
    board[5][4] = 'b'
    board[5][5] = 'b'

    # Row 6, Columns 3: 'w'; Columns 4, 5, 6: 'b'
    board[6][3] = 'w'
    board[6][4] = 'b'
    board[6][5] = 'b'
    board[6][6] = 'b'

    # Print the board
    print_board(board)
    res = search_max(board)
    print(res)