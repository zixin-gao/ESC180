import numpy as np

# # Printing matrices using NumPy:

# # Convert a list of lists into an array:
# M_listoflists = [[1,-2,3],[3,10,1],[1,5,3]]
# M = np.array(M_listoflists)
# # Now print it:
# print(M)

# #Compute M*x for matrix M and vector x by using
# #dot. To do that, we need to obtain arrays
# #M and x
# M = np.array([[1,-2,3],[3,10,1],[1,5,3]])
# x = np.array([75,10,-11])
# b = np.matmul(M,x)        

# print(M)
# print(x)
# #[[ 1 -2  3]
# # [ 3 10  1]
# # [ 1  5  3]]

# # To obtain a list of lists from the array M, we use .tolist()
# M_listoflists = M.tolist() 

# print(M_listoflists) #[[1, -2, 3], [3, 10, 1], [1, 5, 3]]
# print(b)

def print_matrix(M_lol):
    M = np.array(M_lol)
    print(M)

def get_lead_ind(row):
    """
    takes in a list of numbers row
    returns the index of the first non-zero element of row or len(row) if no non-zero
    """
    for i in range(len(row)):
        if row[i] != 0:
            return i
    return len(row)

def get_row_to_swap(M, start_i):
    num_rows_below = len(M) - start_i - 1
    cur_index = get_lead_ind(M[start_i])
    left_most_row = 0

    for i in range(num_rows_below):
        row_ind = get_lead_ind(M[start_i + i + 1])
        if row_ind <= cur_index:
            left_most_row = i + start_i + 1
            cur_index = row_ind

    return left_most_row

def add_rows_coefs(r1, c1, r2, c2):
    length_row = len(r1)
    res = [0]*length_row

    for i in range(length_row):
        res[i] = c1 * r1[i] + c2 * r2[i]
    
    return res

def eliminate(M, row_to_sub, best_lead_ind):
    for i in range(len(M)-row_to_sub-1):
        factor = int(M[i+row_to_sub+1][best_lead_ind]/M[row_to_sub][best_lead_ind])
        M[i+row_to_sub+1] = add_rows_coefs(M[i+row_to_sub+1], 1, M[row_to_sub], -1 * factor)
    return M

def forward_step(M):
    # assume fat and wide matrix - max 
    row = len(M)
    col = len(M[0])

    for i in range(row):
        print('current matrix: ')
        print_matrix(M)
        row_to_swap = get_row_to_swap(M, i)
        if row_to_swap != i:
            M[i], M[row_to_swap] = M[row_to_swap], M[i]
        print("swapped matrix:")
        print_matrix(M)

        best_lead_ind = get_lead_ind(M[i])
        M = eliminate(M, i, best_lead_ind)

M = [[0, 6, 7, 8],
 [5, 5, 1, 1],
 [0, 0, 1,-3],
 [0, 0, 0,-7]]

forward_step(M)
        
