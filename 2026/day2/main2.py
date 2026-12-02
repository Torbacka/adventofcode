from itertools import permutations
from collections import Counter
data =  open("input/input.in").read()
waypoint  = "roygbv"

datas = permutations(data, r=None)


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
    if max_distance < distance:
        max_distance = distance



print(max_distance)
