# experienced = True
# age = 19

# if experienced:
#     if age < 18:
#         wage = 12
#     else:
#         wave = 15

# weight = input("Please input the weight of the egg: ")
# category = 'category!'
# print(f"An egg of weight {weight} is a {category} egg")

# def print_time(sec):
#     hours = sec // 3600
#     minuites = (sec - hours * 3600) // 60
#     seconds = (sec - hours * 3600 - minuites * 60)

#     print(f"{hours} h, {minuites} m, {seconds} s") 

# print_time(70000)

# def current_temp():
#     return current_temp

# def raise_temp(deg):
#     global initial_temp
#     initial_temp += deg

# def lower_temp(deg):
#     global initial_temp
#     initial_temp -= deg

# if __name__ == '__main__':
#     initial_temp = 20

def longest_sequence(search_str, ch):
    count = 0
    for i in range(len(search_str)):
        temp_count = 0
        while i < len(search_str) and search_str[i] == ch:
            temp_count += 1
            i += 1
        count = max(count, temp_count)
    print(count)

longest_sequence('aababbbabb', 'b')






