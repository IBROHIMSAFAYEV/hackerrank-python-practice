# HackerRank: Array Manipulation

import sys
from itertools import accumulate
D = list(map(int, sys.stdin.buffer.read().split()))
n,m = D[0],D[1]
d = [0]*(n+2)
for i in range(2, 2+3*m, 3):
    k = D[i+2]
    d[D[i]] += k
    d[D[i+1]+1] -= k
print(max(accumulate(d)))
