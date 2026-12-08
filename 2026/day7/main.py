import re

from sympy import Eq, solve, symbols


parser = re.compile(r"-?\d+")
lines = [line.strip() for line in open("input/input.in").readlines()]
equations = []
variables = set()
for line in lines:
    if line[-1].isdigit():
        numbers = parser.findall(line)
        groups = line.split(" ")
        x = symbols(f"{groups[0]}x")
        y = symbols(f"{groups[0]}y")
        equations.append(Eq(x , int(numbers[0])))
        equations.append(Eq(y, int(numbers[1])))
        variables.add(x)
        variables.add(y)
    elif 'from' in line:
        numbers = parser.findall(line)
        groups = line.split(" ")
        x = symbols(f"{groups[0]}x")
        y = symbols(f"{groups[0]}y")
        offset_x = symbols(f"{groups[-1]}x")
        offset_y = symbols(f"{groups[-1]}y")
        equations.append(Eq(x , int(numbers[0]) + offset_x))
        equations.append(Eq(y, int(numbers[1]) + offset_y))
        variables.add(x)
        variables.add(y)
        variables.add(offset_x)
        variables.add(offset_y)
    elif 'between' in line:
        groups = line.split(" ")
        x = symbols(f"{groups[0]}x")
        y = symbols(f"{groups[0]}y")
        start_x = symbols(f"{groups[-3]}x")
        start_y = symbols(f"{groups[-3]}y")
        end_x = symbols(f"{groups[-1]}x")
        end_y = symbols(f"{groups[-1]}y")
        equations.append(Eq(x , (start_x + end_x)/2))
        equations.append(Eq(y , (start_y + end_y)/2))
        variables.add(x)
        variables.add(y)
        variables.add(start_x)
        variables.add(start_y)
        variables.add(end_x)
        variables.add(end_y)
print(solve(equations, variables, simply=True, rational=False))
