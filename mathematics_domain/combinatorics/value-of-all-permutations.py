# HackerRank: Value of all Permutations
# https://www.hackerrank.com/challenges/value-of-all-permutations/problem

import sys
from bisect import bisect_right
from collections import Counter
d = list(map(int, sys.stdin.read().split()))
P, N = d[0], d[1]
A = sorted(d[2:2+N])
qs = d[3+N:3+N+d[2+N]]
F = [1] * (N + 2)
for i in range(1, N + 2):
    F[i] = F[i-1] * i % P
den = 1
for c in Counter(A).values():
    den = den * F[c] % P
D = F[N] * pow(den, P-2, P) % P
inv = [0, 1] + [0] * N
for i in range(2, N + 2):
    inv[i] = (P - P // i) * inv[P % i] % P
pre = [0]
for x in A:
    pre.append(pre[-1] + x)
out = []
for m in qs:
    c = bisect_right(A, m)
    out.append(pre[c] % P * D % P * inv[N - c + 1] % P)
print("\n".join(map(str, out)))
