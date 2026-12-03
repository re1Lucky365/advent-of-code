from itertools import combinations

coords = set()

for r, line in enumerate(open(0)):
    for c, char in enumerate(line):
        if char == "#":
            coords.add((r, c))

total = 0

for (r1, c1), (r2, c2) in combinations(sorted(coords), 2):
    if r1 == r2 and (r1 + c2 - c1, c1) in coords and (r2 + c2 - c1, c2) in coords:
        total += 1

print(total)
