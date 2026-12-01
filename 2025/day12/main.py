import math
import re
from collections import defaultdict
from itertools import product

parser = re.compile(r"-?\d+")


def parse():
    lines = [line.strip() for line in open("input/input.in").readlines()]
    count = 0
    for line in lines:
        grid_size, numbers_of_shapes = [list(map(int, parser.findall(i))) for i in line.split(":")]
        count += sum(numbers_of_shapes) * 8 < grid_size[0] * grid_size[1]
    return count

if __name__ == '__main__':
    print(parse())
