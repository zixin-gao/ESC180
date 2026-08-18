# def lowercase(s):
#     return s.lower()

# s = 'HI'
# s = lowercase(s)
# print(s)

def g(L):
    return L.copy()

def g1(L):
    return L

L = [1, 2, 3]
id1 = id(L)
L = g(L)
id2 = id(L)
L = g1(L)
id3 = id(L)