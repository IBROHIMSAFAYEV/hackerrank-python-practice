# HackerRank: Counting the Ways

import sys, os
from math import gcd
from itertools import accumulate
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]
    a = d[1:n + 1] + [1]
    L, R = d[n + 1], d[n + 2]
    D = 1
    for x in a:
        D = D * x // gcd(D, x)
    size = (n + 1) * D
    P = [0] * size
    P[0] = 1
    for x in a:  # multiply by (1-z^D)/(1-z^x)
        if x == D:
            continue
        for r in range(x):
            P[r::x] = accumulate(P[r::x])
        P = [v % M for v in P[:D]] + [(v - w) % M for v, w in zip(P[D:], P)]
    inv = 1
    for i in range(1, n + 1):
        inv = inv * i % M
    inv = pow(inv, M - 2, M)
    def binom(q):  # C(q+n, n)
        r = inv
        for i in range(1, n + 1):
            r = r * ((q + i) % M) % M
        return r
    def F(X):
        res = 0
        for pos in range(X % D, min(size, X + 1), D):
            res += P[pos] * binom((X - pos) // D)
        return res % M
    return (F(R) - F(L - 1)) % M
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
