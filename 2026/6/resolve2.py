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

length= int(math.sqrt(len(points)))

angle = -1
for p in points: 
    if len(points[p])==2:
        angle = p
        break


grid = []
for i in range(0,length):
    grid.append([0]*length)
visu = []
for i in range(0,length):
    visu.append([0]*length)
grid[0][0]=angle
visu[0][0]="    "[:-(len(str(angle)))]+str(angle)
sort = sorted(points[p])
visu[0][1]="    "[:-(len(str(sort[0])))]+str(sort[0])
grid[0][1]=sort[0]
visu[1][0]="    "[:-(len(str(sort[1])))]+str(sort[1])
grid[1][0]=sort[1]
pos = angle
pair = points[angle]
i=1
while i<length:
    for p in points:
        if p != pos and pair.issubset(points[p]):
            pos = p
            pair = points[p]-pair
            grid[i][i]=p
            visu[i][i]="    "[:-(len(str(p)))]+str(p)
            break
    i+=1

for i in range(2,length):
      for p in points:
            if len(points[p])<=3 and grid[0][i-1] in points[p] and p != grid[0][i-2]:
                grid[0][i]=p
                visu[0][i]="    "[:-(len(str(p)))]+str(p)
            elif len(points[p])<=3 and grid[i-1][0] in points[p] and p != grid[i-2][0]:
                grid[i][0]=p
                visu[i][0]="    "[:-(len(str(p)))]+str(p)

for p in points:
    if len(points[p])==3 and grid[0][length-1] in points[p] and p != grid[0][length-2]:
        grid[1][length-1]=p
        visu[1][length-1]="    "[:-(len(str(p)))]+str(p)
    elif len(points[p])<=3 and grid[length-1][0] in points[p] and p != grid[length-2][0]:
        grid[length-1][1]=p
        visu[length-1][1]="    "[:-(len(str(p)))]+str(p)

for i in range(2,length):
      for p in points:
            if len(points[p])<=3 and grid[length-1][i-1] in points[p] and p != grid[length-1][i-2]:
                grid[length-1][i]=p
                visu[length-1][1]="    "[:-(len(str(p)))]+str(p)
            elif len(points[p])<=3 and grid[i-1][length-1] in points[p] and p != grid[i-2][length-1]:
                grid[i][length-1]=p
                visu[i][length-1]="    "[:-(len(str(p)))]+str(p)

for j in range(1,length):
    for i in range(1,length):
        pair = {grid[i-1][j],grid[i][j-1]}
        diag = grid[i-1][j-1]
        for p in points:
            if p != diag and pair.issubset(points[p]):
                grid[i][j]=p
                visu[i][j]="    "[:-(len(str(p)))]+str(p)
                


for l in visu:
    print(l)