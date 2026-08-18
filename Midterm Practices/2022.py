# def get_perfect_squares(n):
#     perfect_squares = []
#     numbers = int(n ** 0.5)
#     for i in range(numbers+1):
#         perfect_squares.append(i ** 2)
    
#     return perfect_squares

# print(get_perfect_squares(36))

# Question 2a)
# def prod(L):
#     product = 1
#     for i in L:
#         product *= i
#     return product

# print(prod([2, 3, 4]))

# Question 2b)
# def duplicates(list0):
#     for i in range(len(list0)-1):
#         if list0[i] == list0[i+1]:
#             return True
#     return False

# print(duplicates([2, 2, 3, 4]))

# Question 3
# def order_num():
#     order_count = -1
#     user_input = ''

#     while user_input.lower() != 'pumpkin spice latte':
#         user_input = input('What is your order? ')
#         order_count += 1
    
#     print(order_count)

# order_num()

# Question 4
# def matrix_sum(A, B):
#     result = []
#     if len(A) != len(B) and len(A[0]) != len(B[0]):
#         return "ERROR"
    
#     for i in range(len(A)):
#         row_list = []

#         for j in range(len(A[0])):
#             row_list.append(A[i][j] + B[i][j])
        
#         result.append(row_list)
    
#     return result
        
# A =  [[5, 0, 0], [0, 0, 1]]
# B =  [[5, 0, 0], [0, 0, 1]]

# print(matrix_sum(A, B))    

# Question 6
# import math

# def next_digit_pi():
#     global cur_digit
#     cur_digit += 1
#     return str(math.pi).replace('.', '')[cur_digit]

# cur_digit = -1
# print(next_digit_pi()) # 3
# print(next_digit_pi()) # 1
# print(next_digit_pi()) # 4
# print(next_digit_pi()) # 1

# Question 5
# def luckiest_kid(haul_dataset):
#     candy_count = {}

#     for house, house_data in haul_dataset.items():
#         for kid, haul in house_data.items():
#             if kid not in candy_count:
#                 candy_count[kid] = len(haul)
#             else:
#                 candy_count[kid] += len(haul)
    
#     max_count = -1
#     for kid, count in candy_count.items():
#         if count > max_count:
#             max_count = count
#             max_kid = kid
    
#     return max_kid

# Halloween_haul = {"house1": {"Annie": ["snickers", "mars"],
# "Johnny": ["snickers"] },
# "house2": {"Annie": ["coffee break", "mars"],
# "Jackie":["coffee break"]}
# }           

s = "acbd"
print(s)
sorted(s)
print(s)



