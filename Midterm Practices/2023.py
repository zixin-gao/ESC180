# # Question 1
# def print_halloween(month, day):
#     if month == 'oct' and day == 31:
#         print("Happy Halloween")
#     else:
#         print('Not Halloween')

# print_halloween('nov', 31)

# # Question 2
# def sum_even_squares(L):
#     res = 0
#     for num in L: 
#         if num % 2 == 0:
#             res += num ** 2
#     return res

# print(sum_even_squares([1, 2, 4, 3]))

# # Question 3
# def is_sorted(L):

#     for num in L:
#         if L.count(num) > 1:
#             return False
    
#     if L == sorted(L) or L == sorted(L, reverse = True):
#         return True
#     return False

# print(is_sorted([1, 2, 3, 4, 5])) # True
# print(is_sorted([4, 2, 1])) # True
# print(is_sorted([5, 2, 10])) # False
# print(is_sorted([1, 2, 2, 3])) # False

# # Question 5
# def count_occurrences(str_list, target):
#     count = 0

#     for object in str_list:
#         if object == target:
#             count += 1
    
#     return count

# print(count_occurrences(["candy", "costumes", "midterms", "candy"], "candy"))

# Question 6
# def most_frequent(faves):
#     fave = ''
#     max_count_of_fav = 0

#     for object in faves:
#         if faves.count(object) > max_count_of_fav:
#             max_count_of_fav = faves.count(object)
#             fave = object
    
#     return fave
# print(most_frequent(["candy", "costumes", "midterms", "candy"]))

# Question 7
# game_over = False
# current_prime = 2

# def is_prime(number):
#     for i in range(2, number):
#         if number % i == 0:
#             return False
#     return True

# def next_prime(current_prime):
#     num = current_prime + 1
    
#     while not is_prime(num):
#         num += 1
    
#     return num


# def check_next_prime(n):
#     global game_over, current_prime

#     if game_over:
#         print("Game is over")
    
#     else:
#         if n == current_prime:
#             print('Correct')
#             current_prime = next_prime(current_prime)
#         else:
#             print('incorrect, game over')
#             game_over = True

# check_next_prime(2) # print "Correct"
# check_next_prime(3) # print "Correct"
# check_next_prime(4) # print "Incorrect, game over"
# check_next_prime(5) # print "Game is over"

# def is_symmetric(M):
#     col, row = len(M), len(M)
#     for i in range(row):
#         for j in range(col):
#             if i != j:
#                 if M[i][j] != M[j][i]:
#                     return False
#     return True

# def is_almost_symmetric(M):

#     col = len(M)
#     for i in range(col):
#         for j in range(col):
#             for k in range(col):
#                 for m in range(col):
#                     M[i][j], M[k][m] = M[k][m], M[i][j]
#                     if is_symmetric(M):
#                         return True
#                     M[k][m], M[i][j] = M[i][j], M[k][m]
#     return False

# print(is_almost_symmetric([[1, 2, 4], [2, 5, 9], [4, 3, 3]]))

# Number of digits we want to calculate
N = 1000

# Scale factor (to shift the decimal point)
scale_factor = 10**(N + 10)  # Adding 10 to ensure precision is maintained
numerator = 4 * scale_factor  # Start with 4 scaled by the factor
pi_scaled = 0
sign = 1

# Leibniz series to compute pi using integers
for i in range(0, 1000):  # Iterate enough times to get accurate result
    term = numerator // (2 * i + 1)
    pi_scaled += sign * term
    sign *= -1  # Alternate the sign

# Remove the scaling
pi_scaled = pi_scaled // scale_factor

# Convert the scaled pi to a string to print the digits
pi_str = str(pi_scaled)

# Print the first N digits, ignoring any decimal point
for digit in pi_str[:N]:
    print(digit)
