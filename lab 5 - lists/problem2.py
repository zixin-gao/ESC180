list = [1,2,3]

def list_to_str(list):
    s = '['
    for num in list:
        if num != list[-1]:
            s = s + str(num) + ', '
        else: 
            s = s + str(num)
    return s + ']'

print(list_to_str(list))
