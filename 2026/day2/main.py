
from collections import Counter
data =  [int(i.strip()) for i in open("input/input.in").readlines()]
cnt = Counter(data)



print(f"part1: {cnt.most_common()[0][0]*cnt.most_common()[1][0]*cnt.most_common()[2][0]}")
print(f"part2: {cnt.most_common()[-1][0]*cnt.most_common()[-2][0]*cnt.most_common()[-3][0]}")