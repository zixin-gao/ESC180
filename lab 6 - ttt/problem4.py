def E(x0, x1, x2, w01, w02, w12):
    term1 = x0 * x1 * w01
    term2 = x0 * x2 * w02
    term3 = x1 * x2 * w12
    return -(term1 + term2 + term3)

def print_all_energies(w01, w02, w12):
    for x0 in [-1, 1]:
        for x1 in [-1, 1]:
            for x2 in [-1, 1]:
                print("x: (", x0, x1, x2, ")", "E:", E(x0, x1, x2, w01, w02, w12))

def print_new_eneregies(x0, x1, x2, w01, w02, w12):
    for i in range(4):
        w01, w02, w12 = optimize_weights(x0, x1, x2, w01, w02, w12)
        # energy = E(x0, x1, x2, w01, w02, w12)
        # print(energy, w01, w02, w12)
        # print("============")
    
    weight = [w01, w02, w12]
    # energy = E(x0, x1, x2, w01, w02, w12)
    return weight
    # print("============")

def optimize_weights(x0, x1, x2, w01, w02, w12):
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

if __name__ == '__main__':
    w01 = 2
    w02 = -1
    w12 = 1

    x0 = int(input('x0: '))
    x1 = int(input('x1: '))
    x2 = int(input('x2: '))

    print(print_new_eneregies(x0, x1, x2, w01, w02, w12))







# part b

