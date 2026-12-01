import math
import re

import numpy as np

parser = re.compile(r"-?\d+")


def comp(new_solution, lights):
    return np.all(new_solution <= lights)

def try_all_buttons(lights, buttons):
    solutions = []
    counter = np.ones(len(lights), dtype=int)
    solutions.append(counter)
    m = 1
    while solutions:
        print(f"Pressed {m}, {len(solutions)}")
        m += 1
        new_solutions = []
        for solution in solutions:
            for button in buttons:
                new_solution = solution.copy()
                new_solution[np.array(button)] += 1
                if np.array_equal(new_solution, lights):
                    return new_solution
                elif comp(new_solution, lights):
                    new_solutions.append(new_solution)

        solutions = new_solutions
    return -1
def parse():
    ret = 0
    lines = [line.strip() for line in open("input/input.in").readlines()]
    for line in lines:
        lights = list(map(int, parser.findall(line[line.index('{')+1:line.index('}')])))
        buttons =[tuple(map(int, parser.findall(button))) for button in line.split(" ")[1:-1]]

        solution, button_presses = try_all_buttons(lights, buttons)
        ret += len(button_presses)
    return ret


if __name__ == '__main__':
    print(parse())
