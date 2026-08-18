# def fewest_coins(change):
#     coins = [100, 25, 10, 5, 1]
#     count = 0

#     for coin in coins:
#         temp_count = change // coin
#         if temp_count > 0:
#             count += temp_count
#             change -= temp_count * coin

#     return count

# print(fewest_coins(40))

# points_to_letters = {
#     1: ["A", "E", "I", "O", "U", "L", "N", "R", "S", "T"],
#     2: ["D", "G"],
#     3: ["B", "C", "M", "P"],
#     4: ["F", "H", "V", "W", "Y"],
#     5: ["K"],
#     8: ["J", "X"],
#     10: ["Q", "Z"]
# }


# def transform(legacy_data):
#     letters_to_points = dict()
#     for point, letter_list in legacy_data.items():
#         for letter in letter_list:
#             letters_to_points.update({letter.lower():point})
        
#     print(letters_to_points)

# transform(points_to_letters)
    
    
# new_dict = dict.fromkeys([1, 2, 3], [11111, 222222, 33333])     
# print(new_dict)

# def add_item(current_cart, items_to_add):
#     """Add items to shopping cart.

#     :param current_cart: dict - the current shopping cart.
#     :param items_to_add: iterable - items to add to the cart.
#     :return: dict - the updated user cart dictionary.
#     """

#     for itemt in items_to_add:
#         if itemt in current_cart:
#             current_cart[itemt] += 1
#         else:
#             current_cart[itemt] = 1

#     print(current_cart)

# add_item({'Apple': 1, 'Banana': 4 }, ('Apple', 'Banana', 'Orange'))

# def sort_receipt(dictionaryList):
#     sorted_list = dict(sorted(dictionaryList.items()))
#     return sorted_list

# print(sort_receipt({'Banana Bread' : {'Banana': 1, 'Apple': 1, 'Walnuts': 1, 'Flour': 1, 'Eggs': 2, 'Butter': 1},
#                       'Raspberry Pie' : {'Raspberry': 1, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1},
#                       "Apple" : {'hello'}}
#                       ))

# def send_to_store(cart, aisle_mapping):
#     """Combine users order to aisle and refrigeration information.

#     :param cart: dict - users shopping cart dictionary.
#     :param aisle_mapping: dict - aisle and refrigeration information dictionary.
#     :return: dict - fulfillment dictionary ready to send to store.
#     """
#     mapped = {}

#     for object, number in cart.items():
#         temp_list = []
#         temp_list.append(number)
#         temp_list.extend(aisle_mapping[object])
#         mapped.update({object:temp_list})
    
#     sorted_map = dict(sorted(mapped.items(), reverse = True))
        
#     return sorted_map

# print(send_to_store({'Banana': 3, 'Apple': 2, 'Orange': 1, 'Milk': 2},
#                   {'Banana': ['Aisle 5', False], 'Apple': ['Aisle 4', False], 'Orange': ['Aisle 4', False], 'Milk': ['Aisle 2', True]}))

# no_rep = list(set(['annie', 'jonnie', 'jackie', 'annie']))
# print(no_rep)
# import math
# count = 0

# def next_digit_pi():
#     global count 

#     digit = str(math.pi).replace(".", '')[count]
#     count += 1
#     return digit

# print(next_digit_pi())

# print(next_digit_pi())

# print(next_digit_pi())

# # a function that accesses how many candy that kid collected at that house
# def kid_haul_in_that_house(kid, house, haul_dict):
#     if kid in house:
#         return len(haul_dict[house][kid])
#     return 0

# # a function that sums the candy that kid has overall
# def kid_haul_total(kid, haul_dict):
#     total_candy = 0
#     for house, house_dict in haul_dict.items():
#         total_candy += kid_haul_in_that_house(kid, house, haul_dict)
#     return total_candy

# # a function that finds all the names 

# harry_potter_dict = {"Voldemort" : "halo", 'Harry Potter': 'Gryffindor', 'Ron Weasley': 'Gryffindor', 'Hermione Granger': 'Gryffindor', 'Albus Dumbledore': 'Gryffindor', 'Luna Lovegood': 'Ravenclaw', 'Draco Malfoy': 'Slytherin', 'Cedric Diggory': 'Hufflepuff', 'Rubeus Hagrid': 'Gryffindor'}
# print(harry_potter_dict.setdefault("Voldemort", "Slytherin"))

# Create a dictionary by extracting the keys from a given dictionary

# # Inputs:
# sample_dict = {
#     "name": "Kelly",
#     "age": 25,
#     "salary": 8000,
#     "city": "New york"}

# # Keys to extract
# keys = ["name", "salary"]

# # Expected Output: {'name': 'Kelly', 'salary': 8000}

# d = {}
# for key in keys:
#     d.update({key: sample_dict[key]})
# print(d)

#Input:
# sample_dict = {
#   'Physics': 82,
#   'Math': 65,
#   'history': 75
# }

# summ = sum(sample_dict.values())
# print(summ)
# num = {}
# for i in range(1, 16):
#     num.update({i:i**2})

# print(num)

"""Write a Python program to create and display all combinations of letters, 
selecting each letter from a different key in a dictionary.
Sample data : {'1':['a','b'], '2':['c','d']}
Expected Output:
ac
ad
bc
bd
"""
def letter_arrangement(letter_dict):
    word_length = len(letter_dict)
    for i in range(1, word_length+1):
        