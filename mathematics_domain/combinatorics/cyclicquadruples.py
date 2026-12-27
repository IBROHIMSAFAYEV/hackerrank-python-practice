# HackerRank: Cyclic Quadruples
# https://www.hackerrank.com/challenges/cyclicquadruples/problem

import sys
M = 10**9+7
S = []
for m in range(16):
    g = [0, 1, 2, 3]
    for e in range(4):
        if m >> e & 1:
            a, b = g[e], g[(e+1) % 4]
            g = [a if x == b else x for x in g]
    S.append(((-1)**bin(m).count('1'), [[i for i in range(4) if g[i] == c] for c in set(g)]))
d = list(map(int, sys.stdin.read().split()))
for t in range(d[0]):
    q = d[1+8*t:9+8*t]
    L = q[::2]
    R = q[1::2]
    ans = 0
    for s, bl in S:
        for b in bl:
            s *= max(0, min(R[i] for i in b) - max(L[i] for i in b) + 1)
        ans += s
    print(ans % M)
