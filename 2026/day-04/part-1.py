def can_align(text, size):
    for i in range(size):
        j = set(text[i::size]) - {"?"}
        if len(j) > 1:
            return False
    return True


total = 0

for line in map(str.strip, open(0)):
    for size in range(1, len(line) + 1):
        if can_align(line, size):
            total += size
            break

print(total)
