# HackerRank: GCD Matrix

import sys
from operator import mul
def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m, q = d[:3]
    a, b, p = d[3:3 + n], d[3 + n:3 + n + m], 3 + n + m
    N = max(max(a), max(b))
    mu = [1] * (N + 1)
    comp = bytearray(N + 1)
    for i in range(2, N + 1):
        if not comp[i]:
            for j in range(i, N + 1, i):
                comp[j] = 1
                mu[j] = -mu[j]
            for j in range(i * i, N + 1, i * i): mu[j] = 0
    mu = mu[1:]
    for _ in range(q):
        r1, c1, r2, c2 = d[p:p + 4]
        p += 4
        A, B = bytearray(N + 1), bytearray(N + 1)
        for x in a[r1:r2 + 1]: A[x] = 1
        for x in b[c1:c2 + 1]: B[x] = 1
        G = [0] * (N + 1)
        for i in range(1, N + 1):
            s = sum(A[i::i])
            if s: G[i] = s * sum(B[i::i])
        r = 0
        for i in range(1, N + 1):
            if G[i] and (2 * i > N or sum(map(mul, G[i::i], mu)) > 0): r += 1
        print(r)
main()
