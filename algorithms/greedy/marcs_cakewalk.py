# HackerRank: Marc's Cakewalk

import os 
n = int(input())
a = sorted(map(int, input().split()), reverse=True)
res = sum(c << i for i, c in enumerate(a))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
