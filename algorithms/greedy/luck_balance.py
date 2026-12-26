# HackerRank: Luck Balance

import os 
n, k = map(int, input().split())
c = [tuple(map(int, input().split())) for _ in range(n)]
imp = sorted((l for l, t in c if t == 1), reverse=True)
res = sum(l for l, t in c if t == 0) + sum(imp[:k]) - sum(imp[k:])
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
