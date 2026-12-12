import heapq
import itertools
from collections import defaultdict, deque

graphs_raw = [graph for graph in open("input/input.in").read().split("\n\n")]
graphs = []
for i, graph in enumerate(graphs_raw):
    graphs.append([])
    for y, line in enumerate(graph.split('\n')):
        graphs[i].append(list(line))

def h(point, goal):
    return abs(point[0] - goal[0]) + abs(point[1] - goal[1])

def find_neighbors(point, grid):
    neighbors = []
    for x_offset, y_offset in [(0,1), (1,0), (-1,0), (0,-1)]:
        x_new = point[0] + x_offset
        y_new = point[1] + y_offset
        if 0 <= x_new <len(grid[0]) and 0 <= y_new < len(grid) and (grid[y_new][x_new] == '.' or grid[y_new][x_new] == 'S'):
            neighbors.append((x_new, y_new))
    return neighbors

def reconstruct_path(came_from, current):
    total_path = deque(current)
    while current in came_from.keys():
        current = came_from[current]
        total_path.appendleft(current)
    return total_path

def a_star(start, goal, grid):
    counter = itertools.count()  # tie-breaker
    open_heap = [(0, next(counter), start)]
    came_from = {}
    g_score = defaultdict(lambda: 9223372036854775807)
    g_score[start] = 0


    while open_heap:
        cost, _, current = heapq.heappop(open_heap)
        if cost > g_score[current]:  # stale entry, a cheaper one was already handled
            continue
        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in find_neighbors(current, grid):
            new_g = g_score[current] + 1  # or the cell's/edge's cost
            if new_g < g_score[neighbor]:
                g_score[neighbor] = new_g
                came_from[neighbor] = current
                heapq.heappush(open_heap, (new_g, next(counter), neighbor))
    return None
p = 1
for graph in graphs:
    starts = [(i, 1) for i, value in enumerate(graph[1]) if value == '@']
    goals = [(i, len(graph) - 2) for i, value in enumerate(graph[-2]) if value == 'S']
    paths = 0
    for i in range(len(starts)):
        paths += len(a_star(starts[i], goals[i], graph)) -2
    print(paths)
    p *= paths
print()
print(p)