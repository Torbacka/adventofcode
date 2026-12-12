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
            if g[neighbours_y][neighbours_x] == '7' and (x_offset == 1 or y_offset == -1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == 'F' and (x_offset == -1 or y_offset == -1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == 'L' and (x_offset == -1 or y_offset == 1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == 'J' and (x_offset == 1 or y_offset == 1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == '|' and (y_offset == 1 or y_offset == -1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == '-' and (x_offset == 1 or x_offset == -1):
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
            elif g[neighbours_y][neighbours_x] == '.':
                neighbours.append((x_offset, y_offset, g[neighbours_y][neighbours_x]))
    if len([n for n in neighbours if n[-1] != '.']) == 2:
        neighbours = [i for i in neighbours if i[-1] != '.']
    return {(i[0], i[1]) for i in neighbours}


def fix_traces(g):
    copy_g = [line.copy() for line in g]
    for y, line in enumerate(g):
        for x, value in enumerate(line):
            if value != '.':
                continue
            neighbours = find_neighbours((x, y), g)
            if len(neighbours) > 2:
                continue
            elif {(0, 1), (1, 0)} == neighbours:
                copy_g[y][x] = 'F'
            elif {(0, -1), (1, 0)} == neighbours:
                copy_g[y][x] = 'L'
            elif {(0, -1), (-1, 0)} == neighbours:
                copy_g[y][x] = 'J'
            elif {(0, 1), (-1, 0)} == neighbours:
                copy_g[y][x] = '7'
            elif {(0, 1), (0, -1)} == neighbours:
                copy_g[y][x] = '|'
            elif {(1, 0), (-1, 0)} == neighbours:
                copy_g[y][x] = '-'
    return copy_g


g = fix_traces(graph)
print_graph(g)
while g != graph:
    graph = g
    g = fix_traces(g)
    print_graph(g)


s = 0
base_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}
for y, line in enumerate(graph):
    for x, value in enumerate(line):
        if value != '.' and value != '#':
            s += base_time[value]*(1 + y + x*1000)
print(s)