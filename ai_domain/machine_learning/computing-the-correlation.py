# HackerRank: Day 5: Computing the Correlation
# https://www.hackerrank.com/challenges/computing-the-correlation/problem

import sys
d = list(map(int, sys.stdin.buffer.read().split()))
n = d[0]
m, p, c = d[1:3 * n + 1:3], d[2:3 * n + 1:3], d[3:3 * n + 1:3]
def corr(x, y):
    sx, sy = sum(x), sum(y)
    sxy = sum(a * b for a, b in zip(x, y))
    sxx = sum(a * a for a in x)
    syy = sum(a * a for a in y)
    den = ((n * sxx - sx * sx) * (n * syy - sy * sy)) ** 0.5
    return (n * sxy - sx * sy) / den if den else 0.0
print("%.2f" % corr(m, p))
print("%.2f" % corr(p, c))
print("%.2f" % corr(c, m))
