data =  open("input/input.in").read()
waypoint  = "roygbv"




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



print(distance)
