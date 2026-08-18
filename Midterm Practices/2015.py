# def wish_happy_holiday(holiday_name):
#     return "Happy " + holiday_name + "!"

# def print_first_half(L):
#     for i in range(len(L) // 2):
#         print(L[i])

# def h():
#     global trick
#     trick = 'trick'
#     return 'treat'

# trick = "midterm"
# treat = "exam"
# treat = h()
# print(trick + " or " + treat) #should print "trick or treat"

# # d
# x = 3
# y = x - 2 # y = 1
# y += (x + y) # x + y = 4, y = 5
# x = 7
# print(x, y) # 7 5

# 2A
# def count_engineers(costumes):
#     count = 0
#     for costume in costumes:
#         if costume == "engineer":
#             count += 1
#     return count
        
# 2B
# for i in range(2, 272484):
#     if 272483 % i == 0:
#         print(i)
#         break

#5
# # takes in a dictionary and returns the name of the kid who collected the most candy items
# def luckiest_kid(haul_dataset):
#     hauls = {}
#     for house, kid in haul_dataset.items():
#         if kid in hauls.keys():
#             hauls[kid] += len(kid)
#         else:
#             hauls.update({kid:len(kid)})
    
#     candy_max = 0
#     for kid_name, candy_count in hauls:
#         candy_max = max(candy_count, candy_max)

#     for kid_name, candy_count in hauls:
#         if candy_count == candy_max:
#             return kid_name

# halloween_haul = {"house1": {"Annie": ["snickers", "mars"], 
# "Johnny": ["snickers"] }, "house2": {"Annie": ["coffee break", "mars"],
# "Jackie":["coffee break"]}}

# print(luckiest_kid(halloween_haul))

# def lookup_user_by_password(passwords, pwd):
#     for user, password in passwords.items():
#         if pwd == password:
#             return user
#     return False

# def f(n):
#     print(n)

# n = 1
# m = 2
# f(m)

# def f(L):
#     L = [3]

# L = [5]
# f(L)
# print(L[0])

# def f():
#     L[0] = 0
#     L = [4, 5, 6]
# L = [1, 2, 3]
# f()
# print(L)

# L = [[1, 2], 3]
# M = L[:]
# M[0][1] = 5
# M[1] = 5
# print(L)

# def is_symmetric(L):
#     slice_len = len(L) // 2
#     if L[:slice_len] == L[-1:-slice_len-1:-1]:
#         return True
#     return False

# def is_almost_symmetric(L):
#     for i in L:
#         for j in L:
#             L[i], L[j] = L[j], L[i]
#             if is_symmetric:
#                 return True
#     return False

# L = [1, 2, 1, 2]
# print(is_almost_symmetric(L))

# Question 6
def sum0(L):
    for a in [True, False]:
        for b in [True, False]:
            for c in [True, False]:
                for d in [True, False]:
                    for e in [True, False]:
                        for f in [True, False]:
                            for g in [True, False]:
                                for h in [True, False]:
                                    in_subset_or_not = [a,b,c,d,e,f,g,h]

                                    subset = []
                                    for i in range(8):
                                        if in_subset_or_not[i] == True:
                                            subset.append(L[i])
                                            if sum(subset) == 0:
                                                return True

    return False

print(sum0([-3, 10, 20, 5, 10, 11, 2, 1]))   
    
    


                

