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

dict = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}
for c in line :
    dict[c] = dict[c]+1

res = 0
step = 6
for c in "rvbgyo" :
    if dict[c]!=0 : 
        res = res + step + (dict[c]-1)*6
        step=5 
    else :
        step-=1
print(res)