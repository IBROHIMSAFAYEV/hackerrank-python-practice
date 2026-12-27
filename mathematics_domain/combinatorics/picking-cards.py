# HackerRank: Picking Cards
# https://www.hackerrank.com/challenges/picking-cards/problem

import sys
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
p = 1
for _ in range(d[0]):
    n = d[p]
    c = [0]*(n+1)
    for x in d[p+1:p+1+n]:
        c[x] += 1
    p += n+1
    r = 1
    s = 0
    for i in range(n):
        s += c[i]
        if s <= i:
            r = 0
            break
        r = r*(s-i) % M
    print(r)
