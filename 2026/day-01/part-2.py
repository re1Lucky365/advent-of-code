from collections import Counter

counts = Counter(int(line) for line in open(0))
array = sorted(counts, key=counts.get)
print(array[0] * array[1] * array[2])
