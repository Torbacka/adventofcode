from functools import reduce
from itertools import product

buttons = [line[1:-1] for line in open("input/input.in").read().split()]

def press(display, button):
    string_display = str(display)
    if button.isdigit():
        string_display += button
    elif button[0] == "*":
        return display * int(button[1:])
    elif button[0] == "/":
        return display // int(button[1:])
    elif "->" in button:
        string_display = string_display.replace(*button.split("->"))
    elif button == "oct":
        string_display = f"{display:o}"
    elif button == "bksp":
        string_display = string_display[:-1]
    return int(string_display or 0)

print(sum({reduce(press, seq, 0) for n in range(1, 4) for seq in product(buttons, repeat=n)}))