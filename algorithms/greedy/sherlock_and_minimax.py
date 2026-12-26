# HackerRank: Sherlock and MiniMax

import os 
n = int(input())
a = sorted(map(int, input().split()))
p, q = map(int, input().split())
c = [p, q] + [(x + y) // 2 for x, y in zip(a, a[1:]) if p <= (x + y) // 2 <= q]
res = max(c, key=lambda m: (min(abs(x - m) for x in a), -m))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
