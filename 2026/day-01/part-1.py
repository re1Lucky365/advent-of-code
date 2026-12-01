counts = {}

for line in open(0):
    num = int(line)
    counts[num] = counts.get(num, 0) + 1

by_frequency = sorted(counts, key=counts.get, reverse=True)
print(by_frequency[0] * by_frequency[1] * by_frequency[2])
