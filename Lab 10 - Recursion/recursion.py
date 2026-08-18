def power(x, n):
    if n == 0:
        return x
    else:
        return x * power(x, n-1)
    
"""
power(2, 1) = 2
|
|
power(2, 2) = 2 * 2
|
|
power(2, 3) = 2 * 2 * 2

"""

def sum_digit(n):
    m = str(n)
    if len(m) == 1:
        return n 
    else:
        return int(m[-1]) + sum_digit(int(m[:-1])) 

def split_list(lst, element):
    # replaced list 
    lst.append(None)
    element.append(None)

    ans = []
    lower = 0
    higher = 0

    for i in range(len(lst)):
        if lst[i] in element:
            higher = i
            append_list = lst[lower:higher]
            if append_list:
                ans.append(append_list)
            lower = i+1
  
    return ans
        
print(split_list([1, 2, 6, 4, 5, 3, 7], [3, 6]))