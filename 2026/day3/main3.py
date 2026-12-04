data =[ list(line.strip())  for i, line in enumerate(open("input/input.in").readlines()) ]
print(data)
width = len(data[0])
height = len(data)

def print_graph(graph):
    for y, line in enumerate(graph):
        for x, value in enumerate(line):
            print(value, end='')
        print()

count = 0
for y, line in enumerate(data):
    for x, value in enumerate(line):
        if value == '#':

            for i in range(1, width - x):
                if y+i == width:
                    break
                if data[y+i][x] == '#' and data[y+i][x+i] == '#' and data[y][x+i]== '#':
                    print(f"x = {x}, y = {y}" )
                    count += 1

print(count)
