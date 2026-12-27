# HackerRank: Merge List
# https://www.hackerrank.com/challenges/merge-list/problem

import sys
from math import factorial as f
d = list(map(int, sys.stdin.read().split()))
for t in range(d[0]):
    n, m = d[1+2*t], d[2+2*t]
    print(f(n+m)//f(n)//f(m) % (10**9+7))
