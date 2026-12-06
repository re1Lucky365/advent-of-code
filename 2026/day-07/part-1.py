from fractions import Fraction as F

positions = {}

for line in open(0):
    data = line.split()
    if data[2] == "at":
        positions[data[0]] = ("at", *map(F, data[3].split(",")))
    elif data[2] == "between":
        positions[data[0]] = ("between", data[3], data[5])
    else:
        positions[data[0]] = ("relative", data[4], *map(F, data[2].split(",")))


def get(key):
    data = positions[key]
    if data[0] == "at":
        return (data[1], data[2])
    elif data[0] == "between":
        x1, y1 = get(data[1])
        x2, y2 = get(data[2])
        x, y = ((x1 + x2) / 2, (y1 + y2) / 2)
    elif data[0] == "relative":
        xk, yk = get(data[1])
        x = xk + data[2]
        y = yk + data[3]
    positions[key] = ("at", x, y)
    return (x, y)


print(*get("SHOVEL"), sep=",")
