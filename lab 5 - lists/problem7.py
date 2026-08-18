import random
x0 = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
x1 = [x + 0.1*random.random() for x in x0]

def weighted1(position_list, i):
    v = 0

    if len(position_list) == 0:
        return "empty list"
    
    if i == 1: # at the beginning
        v = (position_list[i-1]) / 0.1
    elif i == len(position_list): # at the end
        v = (position_list[i-1] - position_list[i-2]) / 0.1
    else: # in the middle
        v = (position_list[i] - position_list[i-2]) / 0.2
    
    return v
        

def weighted2(position_list, i):
    v = 0

    if len(position_list) == 0:
        return "empty list"
    elif len(position_list) == 3 and i == 2:
        v = (position_list[i] - position_list[i-2]) / 0.2 
        return v
    
    if i == 1: # at the very beginning
        v = (position_list[i-1]) / 0.1
    elif i == 2: # at the second beginning
        v = (position_list[i] - position_list[i-2]) / 0.2
    elif i == len(position_list): # at the end
        v = (position_list[i-1] - position_list[i-2]) / 0.1
    elif i == len(position_list) - 1: #at the second end
        v = (position_list[i] - position_list[i-2]) / 0.2
    else: # in the middle
        v = (position_list[i+1] - position_list[i-3]) / 0.2
    
    return v

print(weighted1(x1, 4))
print(weighted2(x1, 4))