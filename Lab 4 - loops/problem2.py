answer = 0
i = 0

while (i < 1001):
    answer += (-1)**i / (2*i+1)
    i += 1

print(answer*4)