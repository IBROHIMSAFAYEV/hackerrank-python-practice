# HackerRank: The Longest Increasing Subsequence

import sys
from bisect import bisect_left
a = list(map(int, sys.stdin.buffer.read().split()))
d = []
for x in a[1:a[0] + 1]:
    i = bisect_left(d, x)
    if i == len(d):
        d.append(x)
    else:
        d[i] = x
print(len(d))
