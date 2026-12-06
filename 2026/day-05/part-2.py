buttons = input().split()


def apply(value, button):
    if button[1] == "*":
        output = value * int(button[2:-1])
    elif button[1] == "/":
        output = value // int(button[2:-1])
    elif "->" in button:
        output = int(str(value).replace(button[1], button[4]))
    elif button == "[oct]":
        output = int(oct(value)[2:])
    elif button == "[bksp]":
        output = value // 10
    else:
        output = value * 10 + int(button[1:-1])
    return output if output <= 9999 else value


seen = {0}
search = {0}

while search:
    search = {apply(value, button) for value in search for button in buttons} - seen
    seen |= search

print(sum(seen))
