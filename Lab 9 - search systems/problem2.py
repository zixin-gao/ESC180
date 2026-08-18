import time

def binary_search (L, e):
    low = 0
    high = len(L) -1
    loop_num = 0
    while high - low >= 2:
        loop_num += 1
        mid = (low + high) // 2
        if L[mid] > e:
            high = mid - 1
        elif L[mid] < e:
            low = mid + 1
        else:
            return (mid, loop_num)
        
    if L[low] == e:
        return (low, loop_num)
    elif L[high] == e:
        return (high, loop_num)
    else:
        return (None, loop_num)

L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L1 = [i for i in range(1, 12) if i != 2]
L2 = [i for i in range(1, 102) if i != 2]
L3 = [i for i in range(1, 1002) if i != 2]
L4 = [i for i in range(1, 10002) if i != 2]
L5 = [i for i in range(1, 100002) if i != 2]
L6 = [i for i in range(1, 1000002) if i != 2]
L7 = [i for i in range(1, 10000002) if i != 2]

start = time.time()
binary_search(L1, 2)
end = time.time()
print(end-start)

start = time.time()
binary_search(L7, 2)
end = time.time()
print(end-start)

print(binary_search(L2, 2))
print(binary_search(L3, 2))
print(binary_search(L4, 2))
print(binary_search(L5, 2))
print(binary_search(L6, 2))
print(binary_search(L7, 2))

# c)
# L with size 2n - 1


