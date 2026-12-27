# HackerRank: XOR Matrix

import os 
n, m = map(int, input().split())
a = list(map(int, input().split()))
shifts = [pow(2, b, n) for b in range(64) if (m - 1) >> b & 1]
for s in shifts: a = [x ^ y for x, y in zip(a, a[s:] + a[:s])]
print(*a, file=open(os.environ['OUTPUT_PATH'], 'w'))
