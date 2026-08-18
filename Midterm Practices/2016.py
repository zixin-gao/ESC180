# # Question 1a
# def halloween_reaction(thing):
#     if thing in ['ghost', 'monster', 'midterm']:
#         return "NOO!"
#     return "YAY!"

# # Quetsion 1b
# def print_mid_part(L):
#     for things in L[1:-1]:
#         print(things)

# # question 1c
# def h(L):
#     L[:] = ["fall", 'colors']
    
    

# if __name__ == "__main__":
#     L = ["tricks", "treats"]
#     h(L)
#     print(L) #should print ["fall", "colours"]

# Question 
# x = "Spice"
# y = "Pumpkin"
# x += x
# print(y+x, "Latte")

# # Question 2a
# def odds_sum(L):
#     sum = 0

#     for num in L:
#         if num % 2 == 1:
#             sum += num

#     return sum

# question 2b
# i = 5

# while i < 500:
#     print(i)
#     i += 3

# # Question 3a
# faves = ["candy", "costumes", "weather", "candy"] 
# kids = ["Bob", "Dorothy", "Mike", "Alice"]

# def kids_who_like_candy(faves, kids):
#     candy_kids = []
#     for i in range(len(faves)):
#         if faves[i] == 'candy':
#             candy_kids.append(kids[i])
    
#     return candy_kids

# # Question 3b
# def cube_root(n):
#     if n < 0:
#         for i in range(-1, n - 1, -1):
#             if i * i * i == n:
#                 return i
#     else:
#         for i in range(n+1):
#             if i * i * i == n:
#                 return i
            
# def halloween_surprise():
#     global count
#     count -= 1

#     if count > 0:
#         return count
#     else:
#         return 'surprise'
    
# count = 4

# Question 6
# def has_single_peak(L):
#     i = 1
#     for i < len(L) and L
        
# Question 7
# def max_arrivals_2hrs(arrivals):
#     count = 0

#     for i in range(len(arrivals)):
#         for j in range(i + 1, len(arrivals)):
#             if arrivals[j] - arrivals[i] < 120:
#                 temp_count = j - i + 1
#                 count = max(count, temp_count)
    
#     return count

# arrivals = [0, 30, 40, 150, 160, 170, 370]
# print(max_arrivals_2hrs(arrivals))