l1 = [1, 2, 3, 4]
l2 = [1, 2, 3, 4, 5]
l3 = [1, 2, 3]
l4 = [1, 3, 3]


def list1_start_with_list2(list1, list2):
    if len(list1) < len(list2):
        return False
    else: # list 1 is longer than list 2
        i = 0
        while i < len(list2):
            if list1[i] != list2[i]:
                return False
            i += 1
        return True

print(list1_start_with_list2(l1, l2))
print(list1_start_with_list2(l1, l3))
print(list1_start_with_list2(l1, l4))