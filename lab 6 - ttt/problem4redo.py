def E(x0, x1, x2, w01, w02, w12):
    term1 = x0 * x1 * w01
    term2 = x0 * x2 * w02
    term3 = x1 * x2 * w12

    return - (term1 + term2 + term3)

def print_all_energies(x0, x1, x2, w01, w02, w12):
    print("x: (", x0, x1, x2, ")", "E:", E(x0, x1, x2, w01, w02, w12))

def optimizing_energy(x0, x1, x2, w01, w02, w12):
    if x0 * x1 > 0:
        w01 += 0.1
    else: 
        w01 -= 0.1

    if x1 * x2 > 0:
        w12 += 0.1
    else: 
        w12 -= 0.1

    if x0 * x2 > 0:
        w02 += 0.1
    else:
        w02 -= 0.1
    
    return w01, w02, w12

def repeated_adjusting(x0, x1, x2, w01, w02, w12):
    for i in range(4):
        w01, w02, w12 = optimizing_energy(x0, x1, x2, w01, w02, w12)
        print(E(x0, x1, x2, w01, w02, w12))
    
    stored_weight = [w01, w02, w12]
    return stored_weight

if __name__ == '__main__':
    w01 = 2
    w02 = -1
    w12 = 1

    x0 = -1
    x1 = 1
    x2 = 1

    print(E(x0, x1, x2, w01, w02, w12))
    w01, w02, w12 = repeated_adjusting(x0, x1, x2, w01, w02, w12)

    
    


