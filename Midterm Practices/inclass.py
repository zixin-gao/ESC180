code = ""
alphabet = 'abc'
n = len(alphabet)

for i in range(n):
    line = " " * i + f"for char{i} in alphabet:\n"
    code += line

line = ' ' * (i + 1)
line += "print("

for i in range(n):
    line += f"char{i} + "

line += "'')\n"
code += line
print(code)
exec(code)