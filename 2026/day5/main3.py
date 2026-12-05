from collections import deque
from itertools import permutations, product
from math import ceil, floor

edges =[ line[1:-1]  for line in open("input/input.in").read().split(" ") ]

def calculator(display, button):
    if button.isdigit() and len(str(display)) < 4:
        if display == 0:
            display = int(button)
        else:
            display = str(display) + button
            display = int(display)

    elif button[0] == '*':
        tmp_display = display*int(button[1:])
        if len(str(tmp_display)) <= 4:
            display = tmp_display

    elif button == 'oct':
        tmp_display = int(format(display, 'o'))
        if len(str(tmp_display)) <= 4:
            display = tmp_display

    elif button[0] == '/':
        display //= int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        tmp_display = ""
        for digit in str(display):
            if digit == a:
                tmp_display += b
            else:
                tmp_display += digit
        display = int(tmp_display)

    elif button == 'bksp':
        tmp_display = str(display)[:-1]
        if len(tmp_display) == 0:
            display = 0
        else:
            display = int(tmp_display)
    return display
visited = set()
nodes = deque([0])

while len(nodes) > 0:
    node = nodes.popleft()
    for edge in edges:
        new_node = calculator(node, edge)
        if new_node not in visited:
            nodes.append(new_node)
            visited.add(new_node)

print(sum(visited))
