l1 = [1, 2, 3]
l2 = [2, 3, 4]
l3 = [1, 2, 3]
l4 = [1, 2, 3, 4]

def lists_are_the_same(list1, list2):
    if len(list1) != len(list2):
        return False
    else:
        i = 0
        while i < len(list1):
            if list1[i] != list2[i]:
                return False
            i += 1
        return True

print(lists_are_the_same(l1, l2))
print(lists_are_the_same(l1, l4))
print(lists_are_the_same(l1, l3))