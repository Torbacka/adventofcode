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
                for n in range(0, height - y):
                    if y+i == height:
                        break
                    x_tmp = x
                    y_tmp = y
                    if data[y_tmp+n][x_tmp+i] == '#':
                        x_tmp = x_tmp+i
                        y_tmp = y_tmp+n
                        print(f"y_tmp + i  > heigh: {y_tmp} + {i} > {height}")
                        if y_tmp + i >= height:
                            break
                        if x_tmp-n <0:
                            break
                        if data[y_tmp+i][x_tmp-n] == '#':
                            x_tmp = x_tmp-n
                            y_tmp = y_tmp + i
                            if y_tmp-n < 0:
                                break
                            if x_tmp-i < 0:
                                break
                            if data[y_tmp-n][x_tmp-i] == '#':
                                print(f"x = {x}, y = {y}")
                                count += 1


print(count)
