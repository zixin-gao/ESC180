def insert(L, e):
    return sorted(L + [e])

# print(insert([3.0, 4.0, 5.0], 3.5))

def select_gifts(good_ratings, want_ratings):
    sorted_rating = {}

    for gift in good_ratings:
        sorted_rating[gift] = good_ratings[gift]
    for more_gift in want_ratings:
        if more_gift not in sorted_rating:
            sorted_rating[more_gift] = 0
        sorted_rating[more_gift] += want_ratings[more_gift]
    
    res = []
    max_rating = max(sorted_rating.values())
    for item, rating in sorted_rating.items():
        if rating == max_rating:
            res.append(item)
    
    return res

good_ratings = {"Calc textbook": 5, "iPhone": 1, "Alarm clock": 4, "Notebooks": 4}
want_ratings = {"iPhone": 4, "A+ in CSC": 5, "Calc textbook": 4, "Notebooks": 5}
# print(select_gifts(good_ratings, want_ratings))

# question 3
def transpose(M):
    if len(M) == 0:
        return []

    m = len(M)
    n = len(M[0])
    transposed_M = [0] * n
    for i in range(len(transposed_M)):
        transposed_M[i] = [0] * m
    
    for row_ind in range(m):
        for col_ind in range(n):
            transposed_M[col_ind][row_ind] = M[row_ind][col_ind] 
    
    return transposed_M

def transpose2(M):
    res = []
    for nrow in range(len(M[0])):
        row = []
        for ncol in range(len(M)):
            row.append(M[nrow][ncol])
        res.append(row)
    return res

M = [[5, 6,7],[0,-3,5]]
print(transpose([[5, 6,7],[0,-3,5]]))


# transposed_M = [0] * 3
# transposed_M[0] = [0] * 3

# question 4
def max_rec(L):
    if len(L) == 1:
        return L[0]
    
    res1 = max_rec(L[1:])

    if res1 > L[0]:
        return res1
    else:
        return L[0]

# question 5
def is_fib(L):
    if len(L) == 0:
        return True
    if len(L) == 1:
        return L == [1]
    if len(L) == 2:
        return L == [2]
    
# Question 4
def max_rec(L):
    if len(L) == 1:
        return L[0]

    res1 = max_rec(L[1:])

    if res1 < L[0]:
        return L[0]
    else:
        return res1   
    

# Question 5
def is_fib(L):
    if len(L) == 0:
        return True
    if len(L) == 1:
        return L == [1]
    if len(L) == 2:
        return L == [1, 1]
    
    return L[-1] == L[-2] + L[-3] and is_fib(L[:-1])