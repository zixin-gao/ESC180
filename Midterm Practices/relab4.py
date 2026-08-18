# problem 3a
# def gcd(n, m):
#     max_try = min(n, m)
#     gcd = 1

#     for k in range(1, max_try + 1):
#         if n % k == 0 and m % k == 0:
#             gcd = k

#     return gcd

# print(gcd(22, 10))

# problem 3b
def gcd(n, m):
    k = min(n, m)
    gcd = 1

    for i in range(k):
        if n % k == 0 and m % k == 0:
            gcd = k
            break
        k -= 1

    return gcd    

def simplify_fractions(n, m):
    if m == 0:
        print("error, demoninator cannot be zero")
    else:
        k = gcd(n, m)
        top = n // k
        bottom = m // k

        if bottom == 1:
            print(top)
        else:
            print('{top}/{bottom}'.format(top = top, bottom = bottom))


simplify_fractions(2, 2)

def inputloop():
    name = input("Please Enter a name: ")
    name_final = []

    while name != 'END':
        name_final.append(name)
        name = input("Please Enter a name: ")
         
    print('The names are: ' + ', '.join(name_final))
        
        
inputloop()
    

    