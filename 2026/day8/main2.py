lines = [line.strip().split() for line in open("input/input.in").readlines()]

seed = lines[0][-1]
password_start = int(lines[1][-1]) + 100000000000000 - 1
length = int(lines[2][-1])
for p in range(password_start, password_start + length):
    while p >= len(seed):
        start, N = len(seed), 1
        while start + N <= p:
            start += N
            N += 1
        p = (2 * N - 2) - (p - start)
    print(seed[p], end='')
