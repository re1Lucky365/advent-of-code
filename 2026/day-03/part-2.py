from itertools import combinations

coords = set()

for r, line in enumerate(open(0)):
    for c, char in enumerate(line):
        if char == "#":
            coords.add((r, c))

total = 0

for (r1, c1), (r2, c2) in combinations(sorted(coords), 2):
    dr = r2 - r1
    dc = c2 - c1
    if {
        (r2 + dc, c2 - dr),
        (r1 + dc, c1 - dr),
    } <= coords:
        total += 1

print(total // 2)
