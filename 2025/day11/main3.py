import math
import re
from collections import defaultdict

DAC = "dac"
FFT = "fft"
OUT = "out"
SVR = "svr"

# Bit flags for tracking whether we've visited dac or fft
DAC_BIT = 1
FFT_BIT = 2

def count_paths(graph):

    memo = {}  # (node, mask) -> number of valid paths

    def dfs(node, mask):
        # Update mask when visiting important nodes
        if node == DAC:
            mask |= DAC_BIT
        elif node == FFT:
            mask |= FFT_BIT

        # Base case: reach 'out'
        if node == OUT:
            return 1 if mask == (DAC_BIT | FFT_BIT) else 0

        key = (node, mask)
        if key in memo:
            return memo[key]

        total = 0
        for nxt in graph.get(node, []):
            total += dfs(nxt, mask)

        memo[key] = total
        return total

    # Start from svr with mask = 0 (visited neither dac nor fft)
    return dfs(SVR, 0)


def parse():
    lines = [line.strip() for line in open("input/input.in").readlines()]
    graph = defaultdict(list)

    for line in lines:
        node, rest = line.split(":")
        targets = rest.strip().split()
        graph[node] = targets

    return count_paths(graph)


if __name__ == '__main__':
    print(parse())
