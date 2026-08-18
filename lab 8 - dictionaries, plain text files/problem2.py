# problem 3
with open("data2.txt", 'r') as f:
    for line in f:
        if line.lower().find('lol') != -1:
            print(line.strip())


# problem 4
def dict_to_str(d):
    res = ''
    for key, value in d.items():
        res += f"{key}, {value}\n"
    return res.strip()

# print(dict_to_str({1:2, 5:6}))

# problem 5
def dict_to_str_sorted(d):
    return dict_to_str(dict(sorted(d.items())))

L = {1:2, 0:3, 10:5}
print(dict_to_str_sorted(L))
# print(dict_to_str_sorted(L))