import math

seed = input()[6:]
start = 100000000000000 + int(input()[16:])
length = int(input()[17:])


def get(index):
    if index < len(seed):
        return seed[index]
    step = math.ceil((-1 + (1 + 8 * (index - len(seed) + 1)) ** 0.5) / 2)
    end = step * (step + 1) // 2 + len(seed)
    offset = end - index
    return get(step - 1 + offset - 1)


print("".join(get(index - 1) for index in range(start, start + length)))
