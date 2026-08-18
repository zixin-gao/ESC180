pre_val = 0
cur_val = 25

def display_current_value():
    print(cur_val)

def add(to_add):
    global pre_val, cur_val
    pre_val = cur_val

    cur_val += to_add
    display_current_value()

def mult(to_mult):
    global pre_val, cur_val
    pre_val = cur_val

    cur_val *= to_mult
    display_current_value()

def undo():
    global pre_val, cur_val
    pre_val, cur_val = cur_val, pre_val
    display_current_value()

add(5) # current value: 30
mult(2) # current value: 60
undo() # current value: 30
