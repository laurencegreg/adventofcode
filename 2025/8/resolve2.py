from collections import Counter
import re
import math
f = open("input")
lines = f.readlines()
f.close()

points = [line.strip('\n') for line in lines]

def distance(p1, p2):
    p1s = p1.split(",")
    p2s = p2.split(",")
    return math.sqrt(
        (int(p2s[0]) - int(p1s[0]))**2 +
        (int(p2s[1]) - int(p1s[1]))**2 +
        (int(p2s[2])- int(p1s[2]))**2
    )
distances = []
for i in range(len(points)):
    p1 = points[i]
    for p2 in points[i+1:]:
        distances.append([p1+'|'+p2,distance(p1,p2)])

distances = sorted(distances, key=lambda r: r[1])

circuits = []
connected = set()
sp = distances[i][0].split('|')
circuits.append({sp[0],sp[1]})
connected.add(sp[0])
connected.add(sp[1])
i=1
while len(circuits[0])!=len(points):
    sp = distances[i][0].split('|')
    if sp[0] in connected or sp[1] in connected :
        newCircuits = []
        tmpC = set()
        for c in circuits: 
            if not(sp[0] in c) and not(sp[1] in c):
                newCircuits.append(c)
            else:
                tmpC.update(c)
        tmpC.add(sp[0])
        tmpC.add(sp[1])
        newCircuits.append(tmpC)
        circuits = newCircuits
    else :
        circuits.append({sp[0],sp[1]})
    connected.add(sp[0])
    connected.add(sp[1])
    i+=1
print(sp)
