l1 = [1, 1, 2, 3]
l2 = [1, 2, 3]

def duplicates(list0):
    i = 0
    while i < len(list0) - 1:
        if list0[i] == list0[i+1]:
            return True
        i += 1
    return False

print(duplicates(l1))
print(duplicates(l2))