# approach 2

def gcd(n, m):
    gcd_num = 1
    i = max(n, m)

    while i > 1:
        if (n % i == 0) and (m % i == 0):
            gcd_num = i
            return gcd_num
        i -= 1
    return gcd_num

print(gcd(5, 25))