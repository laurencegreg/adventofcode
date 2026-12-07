from collections import Counter
import re
import math

f = open("input")
lines = f.readlines()
f.close()

points = dict()

for line in lines: 
    sp = line.strip('\n').split("-")
    left = int(sp[0])
    right = list(map(int,sp[1].split(",")))
    if not(left in points):
        points[left]=set(right)
    else : 
        points[left].update(right)
    for r in right : 
        if not(r in points):
            points[r]={left}
        else:
            points[r].add(left)

steps = int(math.sqrt(len(points))//2+1)

angle = -1
for p in points: 
    if len(points[p])==2:
        angle = p
        break

pos = angle
pair = points[angle]
for i in range(1,steps):
    print(pos)
    for p in points:
        if p != pos and pair.issubset(points[p]):
            pos = p
            pair = points[p]-pair
            break

print(pos)
