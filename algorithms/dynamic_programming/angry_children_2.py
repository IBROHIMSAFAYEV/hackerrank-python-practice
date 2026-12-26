# HackerRank: Angry Children 2

import sys
D = list(map(int, sys.stdin.read().split()))
n, k = D[0], D[1]
a = sorted(D[2:2 + n])
s = 0
c = 0
for i in range(k):
    c += a[i] * i - s
    s += a[i]
b = c
for i in range(k, n):
    y = a[i - k]
    x = a[i]
    s -= y
    c += (k - 1) * y - s
    c += (k - 1) * x - s
    s += x
    if c < b:
        b = c
print(b)
