name = ''
name_list = []

while name != "END":
    name = input('Enter a name: ')
    name_list.append(name)


print("The names are: " + ' '.join(name_list))