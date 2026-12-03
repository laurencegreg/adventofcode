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
                if tab[x][j] == '#':
                    dist = x-i
                    if j+dist <len(tab[i]) and tab[i][j+dist]== '#' and tab[x][j+dist]== '#':
                        res+=1
                
print(res)