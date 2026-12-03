from collections import Counter
import re
f = open("input")
lines = f.readlines()
f.close()
res = 0
tab = []
for line in lines : 
    tab.append(list(line.strip('\n')))

for i in range(0,len(tab)):
    for j in range(0,len(tab[i])):
        if tab[i][j] == '#':
            for x in range(i+1,len(tab)):
                for y in range(j,len(tab[i])):
                    if (x!=i or y!=j) and tab[x][y] == '#':
                        dist_x = x-i
                        dist_y = y-j
                        if x+dist_y <len(tab[i]) and y-dist_x>=0 and tab[x+dist_y][y-dist_x]== '#' and i+dist_y <len(tab[i]) and j-dist_x>=0 and tab[i+dist_y][j-dist_x]== '#':
                            res+=1
                
print(res)