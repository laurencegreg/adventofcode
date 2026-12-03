from collections import Counter
import re
f = open("input")
line = f.readlines()
f.close()

dist = {}
path = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}

for c in "roygbv":
    for c2 in "roygbv":
        if c2 == c:
            dist[c+c2]=6
        else : 
            dist[c+c2]=(path[c2]-path[c])%6
        

line = line[0].strip('\n')

pos = "r"
res = 0
for c in line :
    res += dist[pos+c]
    pos = c 
print(res)