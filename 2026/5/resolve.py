from collections import Counter
import re
f = open("input")
line = f.readlines()
f.close()


def create_fun(funStr):
    s = funStr[1:-1]
    if len(s)==1:
        return lambda x : int(s) if x==0 else x*10+int(s)
    elif s[0]=="*":
        return lambda x : x*int(s[1])
    elif s[0]=="/":
        return lambda x : x//int(s[1])
    elif s=="oct":
        return lambda x : int(oct(x)[2:])
    elif s=="bksp":
        return lambda x : 0 if len(str(x))==1 else int(str(x)[:-1])
    else : 
        #->
        return lambda x: int(str(x).replace(s[0],s[-1]))

ops = list(map(create_fun, line[0].strip('\n').split(" ")))

res = set()

def step (depth,val):
    if depth==0:
        res.add(val)
    else:
        res.add(val)
        for op in ops:
            step(depth-1,op(val))

step(3,0)
print(sum(res))