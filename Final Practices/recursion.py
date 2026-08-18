def sum(n):
    if n == 0:
        return 0
    else:
        return n + sum(n-1)

def unique_path(m, n):
    if m == 1 or n == 1:
        return 1
    else:
        return unique_path(m, n-1) + unique_path(n, m-1)
    
def sum_lst(lst):
    total = 0

    for element in lst:
        if type(element) == list:
            total = total + sum_lst(element)
        else:
            total = total + element
    
    return total

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

def sumDigits(n):
    if n // 10 == 0:
        return n
    else:
        last_digit = n % 10
        rest_digit = (n - last_digit) // 10
        return last_digit + sumDigits(rest_digit)

# print(sumDigits(345))

def sum_series(n):
    if n < 0:
        return 0
    else:
        return n + sum_series(n-2)
    
# print(sum_series(6))

def sum_harmonic(n):
    if n == 1:
        return 1
    else:
        return 1/n + sum_harmonic(n-1)
    
def geometric(a, r, n):
    if n == 1:
        return a
    else:
        return r * geometric(n-1)

def GCD(a, b):
    min_val = min(a, b)
    max_val = max(a, b)

    if max_val % min_val == 0:
        return min_val
    else:
        return GCD(max_val, min_val-1)
    
# print([1][1:])

def sorted_timestamps(timestamps):
    # counting sort
    count = [0] * 24 * 60

    # sorting into the count
    for timestamp in timestamps:
        count[timestamp[0] * 60 + timestamp[1]] += 1
    
    res = []
    for i in range(24 * 60):
        res.extend([(i // 60, i % 60)] * count[i])
    
    return res

# print(sorted_timestamps([(5, 10), (2, 40), (22, 59), (5, 10)]))


def subset(lst):
    if not lst:
        return [[]]
    lst_without_first = subset(lst[1:])
    lst_with_first = [[lst[0]] + sub for sub in lst_without_first]
    
    res = []
    res.extend(lst_with_first + lst_without_first)

    return res

# print(subset([1, 2, 3, 4]))

# Define a function 'fold' which takes in an operation f, a base case b, and a list l containing elements 
# [x_1, x_2, x_3, ..., x_n] and computes f( ... f(x_{n-2, f(x_{n-1}, f(x_n b))...)

def f(x, y):
    return x + y

def fold(f, b, Lx):
    if len(Lx) == 1:
        return f(Lx[0], b)
    else:
        return f(Lx[0], fold(f, b, Lx[1:]))
    
Lx = [1, 2, 3, 4]
b = 0
# print(fold(f, b, Lx))

def f():
    print("Solo shot first")
def g():
    print("Greedo shot first")
def h(g):
    g()
h(f)

L = [[5, 6], [7, 8]]
M = L[:][:]
M[1] = [3, 4]
M[0][1] = 2
print(L)