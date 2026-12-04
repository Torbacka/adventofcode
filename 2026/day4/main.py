from math import ceil

lines =[ list(line.strip())  for i, line in enumerate(open("input/input.in").readlines()) ]

s = 0
for line in lines:
    found = False
    for window in range(1, len(line)):
        tests = []
        for i in range(ceil(len(line)/window)):
            tests.append(line[i*window:window + i*window])
        found = True
        for j in range( window):
            c = set()

            for test in tests:

                if j < len(test) and test[j] != '?':
                    c.add(test[j])
                if len(c) > 1:
                    found = False
                    break
            if not found:
                break
        if found:
            print(f"{''.join(line)} size {window}")
            s += window
            break
    if not found:
        s += len(line)

print(s)