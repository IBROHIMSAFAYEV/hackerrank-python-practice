# HackerRank: Max Min

import os, sys 
n, k, *a = map(int, sys.stdin.read().split())
a.sort()
res = min(y - x for x, y in zip(a, a[k-1:]))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
