"""
- parrot trouble from the Warmup-1 section
• sum double from the Warmup-1 section
• sleep in from the Warmup-1 section
• A function named set square(x), which sets the value of the global variable ret square to the
square of x
"""

ret_square = 0

def parrot_trouble(talking, hour):
    return (talking and (hour < 7 or hour > 20))

def sum_double(a, b):
    sum = a + b

    if a == b:
        return 2 * sum
    
    return sum

def sleep_in(weekday, vacation):
    return ((not weekday) or (vacation))

def set_square(x):
    global ret_square
    ret_square = x ** 2