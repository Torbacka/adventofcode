import re
from collections import defaultdict, deque
from math import sqrt, floor


def make_graph(lights):
    graph = defaultdict(list)
    for light in lights:
        for connection in light[1:]:
            graph[light[0]].append(connection)
            graph[connection].append(light[0])
    return graph


parser = re.compile(r"\d+")
lights = [re.findall(parser, line) for line in open("input/input.in").readlines()]
graph = make_graph(lights)

start = []
for key, value in graph.items():
    if len(value) == 2:
        start.append(key)


def init_g():
    g = []
    for y in range(round(sqrt(len(graph.keys())))):
        g.append([])
        for x in range(round(sqrt(len(graph.keys())))):
            g[y].append('')
    return g


def find_free_neighbors(x, y, grid):
    width = height = round(sqrt(len(graph.keys())))
    neighbors = set()
    for x_offset, y_offset in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        new_x = x + x_offset
        new_y = y + y_offset
        if 0 <= new_x < width and 0 <= new_y < height and grid[new_y][new_x] == '':
            neighbors.add((new_x, new_y))
    return neighbors


def find_occupied_neighbors(x, y, grid):
    width = height = round(sqrt(len(graph.keys())))
    neighbors = set()
    for x_offset, y_offset in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        new_x = x + x_offset
        new_y = y + y_offset
        if 0 <= new_x < width and 0 <= new_y < height and grid[new_y][new_x] != '':
            neighbors.add(grid[new_y][new_x])
    return neighbors


def print_graph(graph):
    for line in graph:
        for value in line:
            print(value.rjust(4), end='')
            print(' ', end='')
        print()


def get_connections(nodes, visited):
    c = set()
    for node in nodes:
        for connection in graph[node[2]]:
            if connection not in visited:
                c.add(connection)
    return c


for i in range(10):
    for s in start:
        nodes = [(0, 0, s)]
        visited = {s}
        g = init_g()
        g[0][0] = s

        # ['1290', '1177', '750']
        # ['1290', '1177', '1171']
        while len(nodes) != 0:
            neighbors = set()
            for x, y, node in nodes:
                neighbors.update(find_free_neighbors(x, y, g))
            connections = get_connections(nodes, visited)
            nodes = list()

            possible_placements = defaultdict(list)
            for x, y in neighbors:
                occupied_tiles = find_occupied_neighbors(x, y, g)
                for connection in connections:
                    if occupied_tiles.issubset(set(graph[connection])):
                        possible_placements[(x, y)].append(connection)
            for point, possible_values in sorted(possible_placements.items(), key=lambda x: len(x[1])):
                for value in possible_values:
                    if value not in visited:
                        nodes.append((point[0], point[1], value))
                        visited.add(value)
                        g[point[1]][point[0]] = value
                        break
        middle = floor(len(g) / 2)

        # print_graph(g)

        cords = {}
        winner = None
        for y, line in enumerate(g):
            for x, value in enumerate(line):
                if value == '2026':
                    winner = (x, y)
                if value == '1':
                    cords[value] = (x, y)
                elif value == '2':
                    cords[value] = (x, y)
                elif value == '3':
                    cords[value] = (x, y)

        dis12 = {(abs(47 - 29), abs(30 - 59)),
                 (abs(47 - 56), abs(30 - 35)),
                 (abs(29 - 56), abs(59 - 35))}

        new12 = {(abs(cords['1'][0] - cords['2'][0]), abs(cords['1'][1] - cords['2'][1])),
                (abs(cords['1'][0] - cords['3'][0]), abs(cords['1'][1] - cords['3'][1])),
                (abs(cords['2'][0] - cords['3'][0]), abs(cords['2'][1] - cords['3'][1]))}
        offset1 = (47 - cords['1'][0], 30 - cords['1'][1])
        offset2 = (29 - cords['2'][0], 59 - cords['2'][1])
        offset3 = (56 - cords['3'][0], 35 - cords['3'][1])

        if bool(dis12 == new12) and offset1 == offset2 == offset3:
            print(str(winner[0] + offset1[0]) + ',' + str(winner[1] + offset1[1]))
