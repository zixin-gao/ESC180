# question 1a

# quresiton b
L = [10, 11, 12, 13, 14]
# print(L[i] for i in range(len(L)))

# question e
# question 4
def add_neighbours(lst):
    new_lst = []
    for i in range(len(lst)):
        if i == 0:
            new_lst.append(lst[i] + lst[i+1])
        elif i == len(lst) - 1:
            new_lst.append(lst[i] + lst[i-1])
        else:
            new_lst.append(lst[i-1] + lst[i] + lst[i+1])

    return new_lst

# print( add_neighbours([1,3,5,7]) )

# questioni 5
def difference(dict1, dict2):
    dictfinal = {}
    for key in dict1:
        if key in dict2 and dict1[key] != dict2[key]:
            dictfinal[key] = (dict1[key], dict2[key])
    return dictfinal

d1 = { "a": 1, "b": 2, "c": 3 }
d2 = { "b": 2, "c": 4, "d": 6 }
# print(difference(d1, d2))

# question 7 
def flatten(lstoflst):
    res = []

    for element in lstoflst:
        if type(element) == list:
            res.extend(flatten(element))
        else: 
            res.append(element)
    
    return res

print(flatten([[1,[]],[[[2]],3]]))