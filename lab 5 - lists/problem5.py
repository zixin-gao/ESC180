l1 = [1, 1, 2, 3, 4]
l2 = [1, 2, 3]

def match_pattern(list1, list2):
    if len(list2) > len(list1):
        return False
    
    for i in range(len(list1) - len(list2) + 1):
        if list1[i:i+len(list2)] == list2:
            return True
    
    return False

print(match_pattern(l1, l2))