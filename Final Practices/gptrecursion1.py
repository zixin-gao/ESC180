def permute(s):
    if len(s) == 1:
        return [s]
    
    permutations = []
    for i in range(len(s)):
        current = s[i]
        remaining = s[:i] + s[i+1:]

        permutations.extend(current + substring for substring in permute(remaining)) 
    return permutations

# print(permute('ABC'))

# generating balanced parentheses
def generate_parentheses(n):
    def backtrack(s, left, right, result):
        # If the current string s has reached the maximum length
        if len(s) == 2 * n:
            result.append(s)
            return
        # If we can add a left parenthesis, add it and recurse
        if left < n:
            backtrack(s + '(', left + 1, right, result)
        # If we can add a right parenthesis, add it and recurse
        if right < left:
            backtrack(s + ')', left, right + 1, result)
    
    result = []
    backtrack('', 0, 0, result)
    return result

# Example Usage
parentheses = generate_parentheses(3)
# print(parentheses)  # Output: ['((()))', '(()())', '(())()', '()(())', '()()()']


def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    
    right_merge = merge_sort(lst[:len(lst)//2])
    left_merge = merge_sort(lst[len(lst) // 2:])

    sorted_lst = []
    i, j = 0, 0

    while i < len(left_merge) and j < len(right_merge):
        if left_merge[i] < right_merge[j]:
            sorted_lst.append(left_merge[i])
            i+=1
        else:
            sorted_lst.append(right_merge[j])
            j+=1
    
    sorted_lst.extend(right_merge[j:])
    sorted_lst.extend(left_merge[i:])
    return sorted_lst

unsorted = [38, 27, 43, 3, 9, 82, 10]
sorted_lst = merge_sort(unsorted)
# print(sorted_lst)  # Output: [3, 9, 10, 27, 38, 43, 82]
    
def binary_search(arr, target, right=0, left=None):
    left_idx = 0
    right_idx = len(arr) - 1
    middle_idx = (right_idx - left_idx) // 2

    if not arr:
        return False
    
    if arr[middle_idx] == target:
        return True
    elif arr[middle_idx] < target:
        return binary_search(arr[middle_idx+1:], target)
    else:
        return binary_search(arr[:middle_idx], target)

print(binary_search([1, 3, 5, 7, 9, 11], 7))