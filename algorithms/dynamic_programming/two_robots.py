# HackerRank: Two Robots

from operator import add
I = 10**12
for _ in range(int(input())):
    m, n = map(int, input().split())
    A = [abs(i) for i in range(-m, m + 1)]
    # d[x] + off: best total when the idle robot stands at x and the other at p
    a, p = map(int, input().split())
    off = abs(a - p)
    d = [I] * (m + 1)
    free = 0  # idle robot is not placed yet
    for _ in range(n - 1):
        a, b = map(int, input().split())
        stay = abs(p - a)
        best = min(min(map(add, d, A[m - a:])), free)
        # same robot continues: every state pays stay; else idle robot moves
        off += abs(a - b) + stay
        d[p] = min(d[p], best - stay)
        p = b
    print(min(min(d), free) + off)
