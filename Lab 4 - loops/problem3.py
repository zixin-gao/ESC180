# approach 1

def gcd(n, m):
    gcd_num = 1
    max_num = max(n, m)

    for i in range(1, max_num + 1):
        if (n % i == 0) and (m % i == 0):
            gcd_num = i
            print(gcd_num)
        i += 1

gcd(5, 25)   


        