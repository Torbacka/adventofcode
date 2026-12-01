import math
import re
from itertools import product

parser = re.compile(r"-?\d+")

def try_solution(lights, buttons):
    for button in buttons:
        lights = lights ^ button
    return lights == 0


def try_all_buttons(lights, buttons):
    for i in range(1,10):
        solutions = []
        ## All permutation
        for combo in product(buttons, repeat=i):
            solutions.append(list(combo))
        ## Check solutions
        for solution in solutions:
            if try_solution(lights, solution):
                return len(solution)
    return -1
def parse():
    ret = 0
    lines = [line.strip() for line in open("input/input.in").readlines()]
    for line in lines:
        lights = int("".join("1" if c== "#" else "0" for c in line[line.index('[')+1:line.index(']')][::-1]), 2)
        buttons =[tuple(map(int, parser.findall(button))) for button in line.split(" ")[1:-1]]
        buttons = [sum(int(math.pow(2, n)) for n in button ) for button in buttons]

        ret += try_all_buttons(lights, buttons)
    return ret


if __name__ == '__main__':
    print(parse())
