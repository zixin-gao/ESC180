l = [12, 3,4,5]

def count_events(L):
    s = 0
    for num in L:
        if num % 2 == 0:
            s += 1
    return s


print(count_events(l))