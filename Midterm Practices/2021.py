# # 1a)
# for i in range(100, 201, 2):
#     print(i)

# # 1b)
# def last_ind(L, e):
#     for i in range(len(L)-1, -1, -1):
#         if L[i] == e:
#             return i
#     return None

# print(last_ind([1, 5, 3, 5, 4], 5))

# question 2
# def add_sparse_matrices(A, B, dim):
#     res = []

#     for i in range(dim[0]):
#         res.append([0] * dim[1])
    
#     for coords, number in A.items():
#         res[coords[0]][coords[1]] += number
    
#     for coords, number in B.items():
#         res[coords[0]][coords[1]] += number
    
#     return res

# def gcm(a, b, c, d):
#     largest = a * b * c * d
#     for i in range(1, largest + 1):
#         if i % a == 0 and i % b == 0 and i % c == 0 and i % d == 0:
#             return i
#     return largest

# # Question 4
# def unlock(str):
#     global prev, prev1, prev2

#     if str == 'pumpkin' and prev2 == 'fall' and prev1 == 'costumes' and prev == 'costumes':
#         message = "unlocked"
#     else:
#         message = 'locked'
    
#     # initialize
#     prev2 = prev1
#     prev1 = prev 
#     prev = str

#     print(message) 

# prev2 = ''
# prev1 = ''
# prev = ''

# unlock("ghosts") # returns "locked"
# unlock("leaves") # returns "locked"
# unlock("fall") # returns "locked"
# unlock("costumes") # returns "locked"
# unlock("costumes") # returns "locked"
# unlock("pumpkin") # returns "unlocked"
# unlock("pumpkin") # returns "locked"
# unlock("fall") # returns "locked"
# unlock("costumes") # returns "locked"
# unlock("costumes") # returns "locked"
# unlock("pumpkin") # returns "unlocked"
# unlock("fall") # returns "locked"
  

# question 5
L = [[[1, 2], [3, 4]]]
L1 = L[:]
L1[0][0] = 5
L1[0][1][0] = 6
print(L1)
print(L)

