from collections import Counter
import re
f = open("input")
lines = f.readlines()
f.close()

res = 0
for line in lines :
    line = line.strip('\n')
    long = 0
    found = False
    while not found:
        long +=1
        key = ["?"]*long
        found = True
        if len(line)<=long:
            found = True
        else : 
            split = [line[i:i+long] for i in range(0, len(line), long)]
            it = 0
            while it<len(split) and found:
                s = split[it]
                for i in range(len(s)):
                    if s[i]!="?" and s[i]!=key[i]:
                        if key[i]=='?':
                            key[i]=s[i]
                            print("set key")
                            print(key)
                        else: 
                            found = False
                            print("fail")
                            print(key)
                            print(s)
                            break
                it+=1
    res+=long
                
print(res)
