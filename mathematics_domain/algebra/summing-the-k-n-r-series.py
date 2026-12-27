# HackerRank: Summing the K-N-R Series
# https://www.hackerrank.com/challenges/summing-the-k-n-r-series/problem

import sys
from operator import mul
P = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
qs = [d[1+3*i:4+3*i] for i in range(d[0])]
mx = max(q[0] for q in qs)
rows = []
row = [1]
for k in range(mx + 1):
    rows.append([c if (k-i) % 2 == 0 else -c for i, c in enumerate(row)][:k])
    row = [1] + [(row[i]+row[i+1]) % P for i in range(k)] + [1]
for K, n, r in qs:
    r %= P
    inv = pow(r - 1, P - 2, P)
    top = pow(r, n + 1, P)
    m = n % P
    S = []
    for k in range(K + 1):
        S.append((top - (-1)**k + sum(map(mul, rows[k], S))) * inv % P)
        top = top * m % P
    print(S[K])
