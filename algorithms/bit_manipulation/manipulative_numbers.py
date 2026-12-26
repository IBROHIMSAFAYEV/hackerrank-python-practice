# HackerRank: Manipulative Numbers

import os 
from collections import Counter 
n = int(input())
a = list(map(int, input().split()))
ok = lambda k: max(Counter(x >> k for x in a).values()) * 2 <= n 
res = max((k for k in range(32) if ok(k)), default=-1)
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
