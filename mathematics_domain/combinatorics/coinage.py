# HackerRank: Coinage
# https://www.hackerrank.com/challenges/coinage/problem

import sys
d = list(map(int, sys.stdin.read().split()))
p = 1
for _ in range(d[0]):
    N, A, B, C, D = d[p:p+5]
    p += 5
    t = 0
    for x in range(min(D, N//10) + 1):
        r = N - 10*x
        for y in range(min(C, r//5) + 1):
            q = r - 5*y
            lo = max(0, (q - A + 1)//2)
            hi = min(B, q//2)
            if hi >= lo:
                t += hi - lo + 1
    print(t)
