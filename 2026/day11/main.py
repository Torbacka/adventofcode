

lines = [line.strip() for line in open("input/input.in").readlines()]
locations = 0
for i in range(-10000, 10000):
    acc = i
    for line in lines:
        if 'if' in line:
            line += " else acc"
        s = line.split("=")
        acc = eval(s[1])
    if acc == 2026:
        locations += 1
print(locations)