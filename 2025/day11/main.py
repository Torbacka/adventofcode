import math
import re
from collections import defaultdict
from itertools import product

def bfs_all_path(graph):
    paths =[[node] for node in graph['svr']]
    found_path = []
    while len(paths) > 0:
        new_paths = []
        for path in paths:
            for next in graph[path[-1]]:
                if next == 'out':
                    found_path.append(path)
                else:
                    new = path.copy()
                    new.append(next)
                    new_paths.append(new)
        paths = new_paths
    return found_path



def parse():
    lines = [line.strip() for line in open("input/input.in").readlines()]
    graph = defaultdict()
    for line in lines:
        node, rest = line.split(":")
        connections = rest.strip().split(" ")
        graph[node] = connections

    found_paths = bfs_all_path(graph)
    return len(found_paths)


if __name__ == '__main__':
    print(parse())
