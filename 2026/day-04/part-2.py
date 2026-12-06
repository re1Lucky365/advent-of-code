def can_align(text, size):
    for i in range(size):
        j = set(text[i::size]) - {"?"}
        if len(j) > 1:
            return False
    return True


barcode = "".join(map(str.strip, open(0)))

for size in range(1, len(barcode) + 1):
    if can_align(barcode, size):
        print(size)
        break
