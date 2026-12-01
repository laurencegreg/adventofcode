from collections import Counter
import re
f = open("input")
lines = f.readlines()
f.close()

numbers = {}

for line in lines : 
    num = line.strip('\n')
    if (num in numbers):
        numbers[num]=numbers[num]+1
    else :
        numbers[num]=1

sorted = list(dict(sorted(numbers.items(), key=lambda item: item[1], reverse=True)).keys())
print(int(sorted[0])*int(sorted[1])*int(sorted[2]))