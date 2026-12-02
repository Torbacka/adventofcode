from collections import Counter
from itertools import permutations

data =  open("input/input.in").read()
waypoint  = "roygbv"



cnt  = Counter(data)
item = permutations([i for i in cnt.keys()])
max_distance = 0
for m in item:
    data= []
    for n in m:
        for z in range(cnt[n]):
            data.append(n)

    steps=0
    pos = 0 # 2
    distance = 0
    for i in data:
        for x in range(6):
            pos += 1
            steps += 1
            pos %=6

            if i == waypoint[pos]:
                distance += steps
                steps =0
                break



print(max_distance)
