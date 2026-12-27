# HackerRank: Sherlock and Queries
# https://www.hackerrank.com/challenges/sherlock-and-queries/problem

import sys
M = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
a = [0] + d[2:2 + n]
b = d[2 + n:2 + n + m]
c = d[2 + n + m:2 + n + 2 * m]
f = [1] * (n + 1)
for x, y in zip(b, c):
    if x <= n:
        f[x] = f[x] * y % M
for i in range(1, n + 1):
    if f[i] != 1:
        v = f[i]
        for j in range(i, n + 1, i):
            a[j] = a[j] * v % M
print(*[x % M for x in a[1:]])
