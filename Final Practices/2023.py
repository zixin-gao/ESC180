def print_gifts(names, gifts):
    for i in range(len(names)):
        print(f'{names[i]} will receive: {gifts[i]}')

names = ["Alice", "Bob", "Charlie"]
gifts = ["robot", "train", "EngSci admission offer"]
# print_gifts(names, gifts)

def is_entry_in_matrix(e, M):
    for row in M:
        for ele in row:
            if e == ele:
                return True
    return False

def has_three_white_in_a_row(L):
    length = len(L)
    res = False
    
    for i in range(length-2):
        # True means does not have 'w'
        if L[i] == 'w' and L[i+1] == 'w' and L[i+2] == 'w':
            left, right = False, False
            # check left
            if i-1 < 0 or L[i-1] != 'w':
                left = True
            # check right
            if i+3 == length or L[i+3] != 'w':
                right = True
            # check overall
            if left and right:
                res = True

    return res

# print(
#  has_three_white_in_a_row(["", "b", "w", "w", "w", "b"])
# )
# print( has_three_white_in_a_row(["b", "w", "w", "", "w", "b"]))
# print( has_three_white_in_a_row(["", "w", "w", "w", "w", "b"]))
# print( has_three_white_in_a_row(["w", "w", "w", "", "w", "w", "w"]))
# print(has_three_white_in_a_row(["w", "w", "w", "w", "w", "w"]))

# question 4
def merge_dict(A, B):
    total_keys = set(A.keys() | B.keys())

    res = {}
    for key in total_keys:
        value = []

        if key in A:
            value.append(A[key])
        if key in B:
            value.append(B[key])

        res[key] = value[0] if len(value) == 1 else value
    
    return res

dict1 = {10: "exams", 20: "holidays", "winter": "break"}
dict2 = {30: "lights", "winter": "snow"}
# print(merge_dict(dict1, dict2))
# {10: "exams", 20: "holidays", 30: "lights", "winter": ["break", "snow"]}

# question 5
def remove_duplicate_words(sentence):
    words = sentence.split()
    used_lst = []
    result = []

    for word in words:
        if word not in used_lst:
            used_lst.append(word)
            result.append(word)
    
    return ' '.join(result)

sentence = "happy holidays hope santa gives you a nice gift for the holidays that makes you happy"
# print(remove_duplicate_words(sentence))
# "happy holidays hope santa gives you a nice gift for the that makes you"

# question 6
def log(b, n):

    i = 1
    while b ** i < n:
        i += 1
    
    return i-1

def second_even(L, count=0):
    if not L:
        return []
    
    # not a even number
    if L[0] % 2 != 0:
        return [L[0]] + second_even(L[1:], count)
    # consider the even number case
    elif L[0] % 2 == 0:
        count += 1
        if count > 0 and count % 2 == 0:        # second even number case
            return second_even(L[1:])
        else:
            return [L[0]] + second_even(L[1:], count)

print(second_even([1, 2, 3, 0, 10, 11, 12, 16, 20]))
