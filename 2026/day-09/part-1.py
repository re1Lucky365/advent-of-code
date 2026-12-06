print_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

grid = [["#", *line.strip(), "#"] for line in open(0)]
grid = [["#"] * len(grid[0]), *grid, ["#"] * len(grid[0])]


def deduce(grid, r, c):
    if grid[r][c] != ".":
        return None

    must_top = grid[r - 1][c] in "F7|"
    can_top = must_top or grid[r - 1][c] == "."
    must_bottom = grid[r + 1][c] in "LJ|"
    can_bottom = must_bottom or grid[r + 1][c] == "."
    must_left = grid[r][c - 1] in "FL-"
    can_left = must_left or grid[r][c - 1] == "."
    must_right = grid[r][c + 1] in "7J-"
    can_right = must_right or grid[r][c + 1] == "."

    if can_top + can_bottom + can_left == 1:
        can_right = must_right = True
    if can_top + can_bottom + can_right == 1:
        can_left = must_left = True
    if can_top + can_left + can_right == 1:
        can_bottom = must_bottom = True
    if can_bottom + can_left + can_right == 1:
        can_top = must_top = True

    if must_top + must_bottom + must_left + must_right != 2:
        return None

    return "@@@-@F7@@LJ@|"[must_top * 8 + must_bottom * 4 + must_left * 2 + must_right]


search = [
    (r, c) for r in range(len(grid)) for c in range(len(grid[0])) if deduce(grid, r, c)
]

while search:
    r, c = search.pop()
    if grid[r][c] != ".":
        continue
    d = deduce(grid, r, c)
    grid[r][c] = d
    for nr, nc in [(r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1)]:
        if deduce(grid, nr, nc):
            search.append((nr, nc))

print(
    sum(
        print_times.get(item, 0) * (r + 1 + c * 1000)
        for r, row in enumerate(grid[1:-1])
        for c, item in enumerate(row[1:-1])
    )
)
