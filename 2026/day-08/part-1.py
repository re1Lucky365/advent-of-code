seed = input()[6:]
start = int(input()[16:])
length = int(input()[17:])

string = seed
step = 1

while len(string) < start + length:
    slice = string[step - 1 : step - 1 + step]
    string += slice[::-1]
    step += 1

print(string[start - 1 : start - 1 + length])
