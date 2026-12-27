# HackerRank: Best Sum
# https://www.hackerrank.com/challenges/best-sum/problem

from math import atan2
for _ in range(int(input())):
    n = int(input())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    x = y = 0
    v = []
    for a, b in zip(A, B):
        if b < 0 or (b == 0 and a < 0):
            x += a; y += b
            a = -a; b = -b
        if a or b:
            v.append((atan2(b, a), a, b))
    v.sort()
    best = x * x + y * y
    for s in (1, -1):
        for _, a, b in v:
            x += s * a; y += s * b
            t = x * x + y * y
            if t > best:
                best = t
    print(best)
