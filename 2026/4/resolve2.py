from collections import Counter
import re
f = open("input")
lines = f.readlines()
f.close()

bigLine = ""
for line in lines :
    bigLine += line.strip('\n')

long = 0
found = False
while not found:
    long +=1
    key = ["?"]*long
    found = True
    if len(bigLine)<=long:
        found = True
    else : 
        split = [bigLine[i:i+long] for i in range(0, len(bigLine), long)]
        it = 0
        while it<len(split) and found:
            s = split[it]
            for i in range(len(s)):
                if s[i]!="?" and s[i]!=key[i]:
                    if key[i]=='?':
                        key[i]=s[i]
                    else: 
                        found = False
                        break
            it+=1

                
print(long)
