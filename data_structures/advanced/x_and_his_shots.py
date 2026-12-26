# HackerRank: Mr. X and His Shots

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_left, bisect_right
d = list(map(int, sys.stdin.buffer.read().split()))
n, m = d[0], d[1]
A = sorted(d[2:2+2*n:2])
B = sorted(d[3:2+2*n:2])
t = 0
for k in range(2 + 2*n, 2 + 2*n + 2*m, 2):
    # shots started by D minus shots finished before C
    t += bisect_right(A, d[k+1]) - bisect_left(B, d[k])
OUT(t)
