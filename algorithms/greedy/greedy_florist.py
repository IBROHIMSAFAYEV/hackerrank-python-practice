# HackerRank: Greedy Florist

import os 
n, k = map(int, input().split())
c = sorted(map(int, input().split()), reverse=True)
res = sum(x * (i // k + 1) for i, x in enumerate(c))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
