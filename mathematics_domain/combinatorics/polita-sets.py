# HackerRank: Beautiful Sets
# https://www.hackerrank.com/challenges/polita-sets/problem

import sys
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
N = max(d[1:]) + 2
f = [1]*(N+1)
for i in range(1, N+1):
    f[i] = f[i-1]*i % M
g = [1]*(N+1)
g[N] = pow(f[N], M-2, M)
for i in range(N, 0, -1):
    g[i-1] = g[i]*i % M
for t in range(d[0]):
    n, k = d[1+2*t], d[2+2*t]
    # j runs, each of length >= 2: C(k-j-1, j-1) * C(n-k+1, j)
    e = n-k+1
    s = 0
    for j in range(1, min(k//2, e)+1):
        s += f[k-j-1]*g[j-1] % M*g[k-2*j] % M*(g[j]*g[e-j] % M) % M
    print(s % M*f[e] % M)
