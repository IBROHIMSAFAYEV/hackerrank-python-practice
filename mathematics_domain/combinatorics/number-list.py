# HackerRank: Number List
# https://www.hackerrank.com/challenges/number-list/problem

import sys
d = list(map(int, sys.stdin.read().split()))
p = 1
o = []
for _ in range(d[0]):
    n, k = d[p], d[p+1]
    p += 2
    t = n*(n+1)//2
    r = 0
    for x in d[p:p+n]:
        if x > k:
            r = 0
        else:
            r += 1
            t -= r
    p += n
    o.append(t)
print('\n'.join(map(str, o)))
