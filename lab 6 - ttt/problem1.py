L = [["CIV", 92],
["180", 98],
["103", 99],
["194", 95]]

# problem 1
print(L[2][1])

# problem 2
def get_nums(L):
    num = []

    for i in range(len(L)):
        num.append(L[i][1])
    
    return num

print(get_nums(L))


# problem 3
def lookup(L, num):
    for i in range(len(L)):
        if L[i][1] == num:
            return L[i][0]
    return None

print(lookup(L, 99))



