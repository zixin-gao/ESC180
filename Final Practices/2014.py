# question 1
def most_productive_elf(toys_produced):
    if not toys_produced:
        return 'None'
    sorted_toys = list(sorted(toys_produced.items(), key=lambda item : item[1], reverse=True))
    return sorted_toys[0][0]

toys0 = {"Bob":4000, "Gloria":7000, "Hugo":6000, "Grumbles":42}
# print(most_productive_elf(toys0))

# question 2
def two_smallest1(L):
    # time complexity = nlogn
    sortedL = sorted(L, reverse=True)
    return sortedL[-2:]

# print(two_smallest1([5, 3, 10, 4]))

def two_smallest2(L):
    m1, m2 = max(L[0], L[1]), min(L[0], L[1])
    for i in range(len(L) - 2):
        if L[i] < m1:
            m1, m2 = max(m2, L[i]), min(m2, L[i])


# question 3
def largest_col_sum(M):
    m = len(M)
    n = len(M[0])

    sum_lst = []
    for i in range(n):
        sum_temp = 0

        for j in range(m):
            sum_temp += M[j][i]
        
        sum_lst.append(sum_temp)
    
    return max(sum_lst)

M0=[[1,2,3,4], [5,0,5,0],[6,7,8,9]]
# print(largest_col_sum(M0))

def f(d):
 d1 = {}
 for k in d:
    d1[k] = d[k]
 return d1
d = {1:[[1, 2]], 0:[[3, 4]]}
d1 = f(d)
d1[0][0][0] = 5
# print(d[0])

# question 6
def filter_out_odds(L):
    if not L:
        return []
    if L[0] % 2 == 0:
        return [L[0]] + filter_out_odds(L[1:])
    else:
        return filter_out_odds(L[1:])

# print(filter_out_odds([5,-2, 4, 0, 3, 7, 8]))

def elem_in_elems(L, e):
    for sub in L:
        if e in sub:
            return True
    return False

def f(s, L):
    #s is a string, L is a list of strings
    res = [s]
    for e in L:
        if not elem_in_elems(res, e):
            continue
        prev_res = res[:]
        res = []
        for sub_res in prev_res:
            split_list = sub_res.split(e)
            for i in range(len(split_list)-1):
                res.extend([split_list[i], e])
            res.append(split_list[-1])
    return res

def ev(expr):
    operator = ["+", "-", "*"]
    lst = f(expr, operator)

    if len(lst) == 1:
        return int(lst[0]) if lst[0].isdigit() else None
    
    new = []
    for i in range(len(lst)):
        if lst[i] == "*":
            temp_sum = int(lst[i-1]) * int(lst[i+1])
            lst[i-1] = "0"
            if i-2 > 0:
                lst[i] = lst[i-2]
            else:
                lst[i] = "+"
            lst[i+1] = temp_sum
    
    sum = 0
    for i in range(len(lst)):
        if lst[i] == "+":
            sum += int(lst[i-1]) + int(lst[i+1])
        elif lst[i] == '-':
            sum += int(lst[i-1]) + int(lst[i+1])
    
    return sum

print(ev("14-3*2"))
