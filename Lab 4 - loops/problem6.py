import math

def sig_fig(n):
    accurate = round(math.pi*(10**n))
    calculated = 0
    pi_one_fourth = 0
    terms = 0

    while round(calculated*(10**n)) != accurate:
        pi_one_fourth += (-1)** terms / (2 * terms + 1)
        calculated = 4 * pi_one_fourth
        terms += 1
    
    return terms

print(sig_fig(5))
# gives a sig fig number, n
# returns how many summations needed