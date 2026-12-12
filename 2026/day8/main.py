lines = [line.strip().split() for line in open("input/input.in").readlines()]

password = lines[0][1]
for i in range(int(lines[1][-1])):
    password += password[i:2*i+1][::-1]
    if len(password) >= (int(lines[1][-1]) - 1 + int(lines[2][-1])):
        print(password[int(lines[1][-1])-1: int(lines[1][-1]) + int(lines[2][-1])-1])
        break