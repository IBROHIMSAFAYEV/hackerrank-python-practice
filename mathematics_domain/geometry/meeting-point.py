# HackerRank: Meeting Point
# https://www.hackerrank.com/challenges/meeting-point/problem

import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]
u = [d[1 + 2 * i] + d[2 + 2 * i] for i in range(n)]
v = [d[1 + 2 * i] - d[2 + 2 * i] for i in range(n)]
def f(a):
    o = sorted(range(n), key=a.__getitem__)
    r = [0] * n
    t = sum(a); s = 0
    for k, i in enumerate(o):
        x = a[i]
        r[i] = x * k - s + (t - s) - x * (n - k)
        s += x
    return r
print(min(a + b for a, b in zip(f(u), f(v))) // 2)
