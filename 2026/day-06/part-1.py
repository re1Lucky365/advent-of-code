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

print(grid[size // 2][size // 2])
