graph = [list(line.strip()) for line in open("input/input.in").readlines()]


def print_graph(g):
    for y, line in enumerate(g):
        for x, value in enumerate(line):
            print(value, end='')
        print()


def find_neighbours(point, g):
    height = len(g)
    width = len(g[0])
    neighbours = list()
    for x_offset, y_offset in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
        neighbours_x = point[0] + x_offset
        neighbours_y = point[1] + y_offset
        if 0 <= neighbours_x < width and 0 <= neighbours_y < height and g[neighbours_y][neighbours_x] != '#':
            neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
    return neighbours


def fix_traces(g):
    copy_g = [line.copy() for line in g]
    for y, line in enumerate(g):
        for x, value in enumerate(line):
            if value != '.':
                continue
            neighbours = find_neighbours((x, y), g)
            if len(neighbours) > 2:
                continue
            elif neighbours[0][-1] in {'L', 'J', '.'} and (neighbours[0][0], neighbours[0][1]) == (0, 1) and neighbours[1][-1] in {'7', 'J', '.'} and (neighbours[1][0], neighbours[1][1]) == (1, 0):
                copy_g[y][x] = 'F'
            elif neighbours[0][-1] in {'7', 'J', '.'} and (neighbours[0][0], neighbours[0][1]) == (1, 0) and neighbours[1][-1] in {'F', '7', '.'} and (neighbours[1][0], neighbours[1][1]) == (0, -1):
                copy_g[y][x] = 'L'
            elif neighbours[0][-1] in {'F', 'L', '.'} and (neighbours[0][0], neighbours[0][1]) ==  (-1, 0) and neighbours[1][-1] in {'F', '7', '.'} and (neighbours[1][0], neighbours[1][1]) == (0, -1):
                copy_g[y][x] = 'J'
            elif neighbours[0][-1] in {'L', 'J', '.'} and (neighbours[0][0], neighbours[0][1]) == (0, 1) and neighbours[1][-1] in {'F', 'L', '.'} and (neighbours[1][0], neighbours[1][1]) == (-1, 0):
                copy_g[y][x] = '7'
            elif neighbours[0][-1] in {'L', 'J', '.'} and (neighbours[0][0], neighbours[0][1]) == (0, 1)  and neighbours[1][-1] in {'F', '7', '.'} and (neighbours[1][0], neighbours[1][1]) == (0, -1):
                copy_g[y][x] = '|'
            elif neighbours[0][-1] in {'7', 'J', '.'} and (neighbours[0][0], neighbours[0][1]) == (1, 0)  and neighbours[1][-1] in {'F', 'L', '.'} and (neighbours[1][0], neighbours[1][1]) == (-1, 0):
                copy_g[y][x] = '-'
    return copy_g


g = fix_traces(graph)
print_graph(g)
while g != graph:
    graph = g
    g = fix_traces(g)
    print_graph(g)

