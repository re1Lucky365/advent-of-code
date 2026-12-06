# This takes over a minute to run. You could use Part 1 to pre-emptively calculate the trivial positions and
# even pre-emptively calculate the nontrivial positions that only take one step (e.g. if A is between B and
# C then knowing A and C lets you derive B but it's not something Part 1 requires), but I'm lazy, so that is
# left as an exercise to the reader.

import sympy

equations = []
symbols = {}


def sym(name, suffix):
    key = f"{name}_{suffix}"
    if key not in symbols:
        symbols[key] = sympy.Symbol(key)
    return symbols[key]


for line in open(0):
    data = line.split()
    name = data[0]
    if data[2] == "at":
        x, y = map(int, data[3].split(","))
        equations.append(sym(name, "x") - x)
        equations.append(sym(name, "y") - y)
    elif data[2] == "between":
        equations.append(sym(name, "x") * 2 - sym(data[3], "x") - sym(data[5], "x"))
        equations.append(sym(name, "y") * 2 - sym(data[3], "y") - sym(data[5], "y"))
    else:
        dx, dy = map(int, data[2].split(","))
        equations.append(sym(name, "x") - sym(data[4], "x") - dx)
        equations.append(sym(name, "y") - sym(data[4], "y") - dy)

answers = sympy.solve(equations)
print(f"{answers.get(sym("X", "x"))},{answers.get(sym("X", "y"))}")
