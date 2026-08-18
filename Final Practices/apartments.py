def binary_search(L, target):
    left = 0
    right = len(L) - 1
    
    while left <= right:
        middle = (left + right) // 2
        
        if L[middle] == target:
            return middle
        elif L[middle] > target:
            right = middle - 1
        else:
            left = middle + 1
    
    return -1

def selection_sort(L):
    for i in range(len(L)):
        lowest_idx = i
        for j in range(i+1, len(L)):
            if L[j] < L[lowest_idx]:
                lowest_idx = j
        L[i], L[lowest_idx] = L[lowest_idx], L[i]
    
    return L

def counting_sort(L):
    minVal, maxVal = min(L), max(L)
    count = [0] * (maxVal - minVal + 1)

    for num in L:
        count[num-minVal] += 1
    
    res = []

    for i in range(len(count)):
        while count[i] > 0:
            res.append(minVal + i)
            count[i] -= 1
    
    return res

def mergesort(L):
    length = len(L)
    if length <= 1:
        return L

    left = mergesort(L[:length//2])
    right = mergesort(L[length//2:])

    i = 0
    j = 0

    res = []
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    
    res.extend(right[j:])
    res.extend(left[i:])
    return res

def subset(lst):
    if len(lst) == 1:
        return lst[0]
    
    subsets_without_elem = subset(lst[1:])
    subsets_with_elem = [lst[0] + subsets for subsets in subsets_without_elem]
    return subsets_without_elem + subsets_with_elem

def is_sorted(L):
    if not L:
        return True
    
    non_increasing = all(L[i] <= L[i+1] for i in range(len(L) - 1))
    non_decreasing = all(L[i] >= L[i+1] for i in range(len(L) - 1))
    return non_increasing or non_decreasing