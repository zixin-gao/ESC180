#1
def get_repeating_ints(L):
    L_min = min(L)
    L_max = max(L)

    sparce = [0] * (L_max - L_min + 1)

    for num in L:
        sparce[num - L_min] += 1
    
    repeating = []
    for i in range(len(sparce)):
        if sparce[i] > 1:
            repeating.append(i + L_min)
    
    return repeating


# print(get_repeating_ints([6, 7, 6, 5, 1, 5, 6]))
# # [5, 6]
# print(get_repeating_ints([1, 2, 3]))
# []


# question 2
def my_median(L):

    for i in range(len(L)):
        cur_min_index = i
        for j in range(i+1, len(L)):
            if L[j] < L[cur_min_index]:
                cur_min_index = j
            L[i], L[cur_min_index] = L[cur_min_index], L[i]

    return L[len(L) // 2]

# print(my_median([5.0, 2.0, 4.0, 1.0, 3.0]))

# problem 3
def top10requests(requests):
    re_dict = {}

    for request in requests:
        if request not in re_dict:
            re_dict[request] = 1
        else:
            re_dict[request] += 1
    
    sorted_re = dict(sorted(re_dict.items(), key=lambda item: item[1], reverse = True))
    top10 = list(sorted_re.keys())[:10]
    top10 = sorted(top10)
    return top10

def every_third(lst):

    if len(lst) < 3:
        return []
    else:
        return [lst[2]] + every_third(lst[3:])

# print(every_third([5, 6, 7, 12, 0, 4, 6]) )

# def f(L):
#  L = ["holidays"]
# L = ["happy"]
# f(L)
# print(L)

# L = [[[1, 2], 3], [4]]
# L1 = []
# for sublist in L:
#     L1.append(sublist[:])
# L[0][0][0] = 5
# L[0][1] = 5
# L[1][0] = 5
# print(L)
# print(L1)

