# HackerRank: Chief Hopper

import os 
n = int(input())
h = list(map(int, input().split()))
e = 0
for x in reversed(h): e = (e + x + 1) // 2
print(e, file=open(os.environ['OUTPUT_PATH'], 'w'))
