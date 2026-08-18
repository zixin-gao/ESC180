
# # problem 1
# def count_events(L):
#     count = 0

#     for num in L:
#         if num % 2 == 0:
#             count += 1
    
#     return count

# # problem 2
# list0 = [1, 2, 3]

# def list_to_str(L):
#     final_str = ''

#     for num in L:
#         final_str += str(num)

#     return final_str

# print(list_to_str(list0))

# problem 3
# def lists_are_the_same(list1, list2):
#     if len(list1) != len(list2):
#         return False
#     else: 
#         for i in range(len(list1)):
#             if list1[i] != list2[i]:
#                 return False
#     return True

# l1 = [1, 2, 3]
# l2 = [4, 5, 6]
# l3 = [1, 2, 3]
# print(lists_are_the_same(l1, l2))
# print(lists_are_the_same(l1, l3))

# # problem 4
# def list1_start_with_list2(list1, list2):
#     if len(list1) < len(list2):
#         return False
#     else:
#         slice_len = len(list2)
#         if list1[:slice_len] == list2:
#             return True
#     return False

# l1 = [1,2,3,4]
# l2 = [1,2,3, 4, 5]
# print(list1_start_with_list2(l1, l2))

# problem 5
# def match_pattern(list1, list2):
#     if len(list2) > len(list1):
#         return False
#     else: 
#         slice_len = len(list2)
#         for i in range(len(list1) - slice_len + 1):
#             if list1[i:i+slice_len] == list2:
#                 return True
#     return False

# l2 = [1,2,3,4]
# l1 = [1,2,3, 3, 5]
# print(match_pattern(l1, l2))

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change
