buttons = input().split()


def apply(value, button):
    if button[1] == "*":
        return value * int(button[2:-1])
    if button[1] == "/":
        return value // int(button[2:-1])
    if "->" in button:
        return int(str(value).replace(button[1], button[4]))
    if button == "[oct]":
        return int(oct(value)[2:])
    if button == "[bksp]":
        return value // 10
    return value * 10 + int(button[1:-1])


seen = {0}
search = {0}

for _ in range(3):
    search = {apply(value, button) for value in search for button in buttons} - seen
    seen |= search

print(sum(seen))
