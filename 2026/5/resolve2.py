from collections import Counter
import re
f = open("input")
line = f.readlines()
f.close()


def create_fun(funStr):
    s = funStr[1:-1]
    if len(s)==1:
        return lambda x : int(s) if (x==0 or x*10+int(s) >= 10000) else x*10+int(s)
    elif s[0]=="*":
        return lambda x : x*int(s[1]) if x*int(s[1]) < 10000 else x
    elif s[0]=="/":
        return lambda x : x//int(s[1])
    elif s=="oct":
        return lambda x : int(oct(x)[2:]) if int(oct(x)[2:]) < 10000 else x
    elif s=="bksp":
        return lambda x : 0 if len(str(x))==1 else int(str(x)[:-1])
    else : 
        #->
        return lambda x: int(str(x).replace(s[0],s[-1]))

ops = list(map(create_fun, line[0].strip('\n').split(" ")))

res = set()
res.add(0)
length = 0
while len(res)!= length:
    length = len(res)
    itRes = set(res)
    for val in itRes:
        for op in ops:
            res.add(op(val))
print(sum(res))