# HackerRank: Candies

import os, sys 
r = [int(x) for x in sys.stdin.read().split()][1:]
n = len(r)
c = [1] * n 
for i in range(1, n): c[i] = (c[i-1] + 1 if r[i] > r[i-1] else 1)
for i in range(n-2, -1, -1): c[i] = (max(c[i], c[i+1] + 1) if r[i] > r[i+1] else c[i])
print(sum(c), file=open(os.environ['OUTPUT_PATH'], 'w'))
