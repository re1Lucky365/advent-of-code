connections = {}

for line in open(0):
    left, right = line.split("-")
    left = int(left)
    right = set(map(int, right.split(",")))
    connections[left] = connections.get(left, set()) | right
    for node in right:
        connections[node] = connections.get(node, set()) | {left}

size = int(len(connections) ** 0.5)
grid = [[None] * size for _ in range(size)]

grid[0][0] = [node for node in connections if len(connections[node]) == 2][0]
grid[0][1] = list(connections[grid[0][0]])[0]
seen = {grid[0][0], grid[0][1]}

for i in range(2, size):
    grid[0][i] = [
        node
        for node in connections[grid[0][i - 1]]
        if node not in seen and len(connections[node]) < 4
    ][0]
    seen.add(grid[0][i])

for r in range(1, size):
    for c in range(size):
        grid[r][c] = list(connections[grid[r - 1][c]] - seen)[0]
        seen.add(grid[r][c])


def find(grid, num):
    for r, row in enumerate(grid):
        for c, elem in enumerate(row):
            if elem == num:
                return (r, c)


def get_offset(grid):
    r1, c1 = find(grid, 1)
    r2, c2 = find(grid, 2)
    r3, c3 = find(grid, 3)
    if (r2 - r1, c2 - c1) == (29 - 47, 59 - 30) and (r3 - r1, c3 - c1) == (
        56 - 47,
        35 - 30,
    ):
        return (47 - r1, 30 - c1)
    return None


while True:
    offset = get_offset(grid)
    if offset:
        break
    grid = list(map(list, zip(*grid)))
    offset = get_offset(grid)
    if offset:
        break
    grid = grid[::-1]

dr, dc = offset

for r, row in enumerate(grid):
    for c, elem in enumerate(row):
        if elem == 2026:
            print(f"{r + dr},{c + dc}")
            break
