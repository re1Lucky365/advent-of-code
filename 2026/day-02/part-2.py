from collections import Counter

program = Counter(map("roygbv".index, input()))

current = 0
distance = 0

distance += program.get(0, 0) * 6

for next in range(5, 0, -1):
    if program.get(next, 0) >= 1:
        distance += (next - current) % 6 + (program[next] - 1) * 6
        current = next

print(distance)
