current = 0
distance = 0

for next in map("roygbv".index, input()):
    distance += (next - current) % 6 or 6
    current = next

print(distance)
