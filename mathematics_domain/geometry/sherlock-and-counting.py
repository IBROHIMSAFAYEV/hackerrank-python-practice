# HackerRank: Sherlock and Counting
# https://www.hackerrank.com/challenges/sherlock-and-counting/problem

import sys
from math import sqrt
def ceil_sqrt(x):
    s = int(sqrt(x))
    while s*s < x:
        s += 1
    while s > 0 and (s-1)*(s-1) >= x:
        s -= 1
    return s
d = list(map(int, sys.stdin.read().split()))
out = []
for i in range(1, 2*d[0]+1, 2):
    n, k = d[i], d[i+1]
    D = n*n - 4*n*k
    out.append(n-1 if D <= 0 else (n - ceil_sqrt(D))//2*2)
print("\n".join(map(str, out)))
