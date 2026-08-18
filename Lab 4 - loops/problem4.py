gcd_num = 1

def gcd(n, m):
    global gcd_num

    i = max(n, m)

    while i > 1:
        if (n % i == 0) and (m % i == 0):
            gcd_num = i
            return gcd_num
        i -= 1
    return gcd_num

def simply_fraction(n, m):
    n = n / gcd_num
    m = m / gcd_num
    print(int(n), "/", int(m))

print(gcd(8,4))
simply_fraction(8, 4)