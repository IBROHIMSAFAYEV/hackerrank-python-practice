# HackerRank: Kindergarten Adventures

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]
t = data[1:n+1]
d = [0] * (n + 1)
# student i fails for the t[i] starting points i-t[i]+1 .. i (circular)
for i in range(n):
    k = t[i]
    if k == 0:
        continue
    lo = i - k + 1
    if lo >= 0:
        d[lo] += 1
        d[i + 1] -= 1
    else:
        d[0] += 1
        d[i + 1] -= 1
        d[lo + n] += 1
        d[n] -= 1
best = n + 1
ans = 0
cur = 0
for x in range(n):
    cur += d[x]
    if cur < best:
        best = cur
        ans = x + 1
OUT(ans)
