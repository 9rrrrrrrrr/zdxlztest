string = '+12+3+4+5-3'
sum = int(string[0])
i = 0
for j in string:
    if j == '+':
        #print(string[i+1])
        sum = sum + int(string[i+1])
        #print(sum)
    elif j == '-':
        sum = sum - int(string[i+1])
        print(sum)
    i = i+1


