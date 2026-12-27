# HackerRank: Permutation Problem
# https://www.hackerrank.com/challenges/permutation-problem/problem

import sys
# g_j(n+1,k) = j*(g_j(n,k) - C(n,k)*g_{j-1}(n-k,k)); strings of length n over j symbols, each used <= k times
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
q = [(d[i], min(d[i], d[i+1])) for i in range(1, 2*d[0]+1, 2)]
N = max(n for n, k in q)
f = [1]*(N+1)
for i in range(1, N+1):
    f[i] = f[i-1]*i % M
v = [pow(x, M-2, M) for x in f]
P = [[j**n % M for n in range(N+1)] for j in range(11)]
T = {}
c9 = 9*pow(10, M-2, M) % M
for k in set(k for n, k in q):
    C = [f[n]*v[k] % M*v[n-k] % M for n in range(k, N)]
    g = P[0]
    for j in range(1, 11):
        h = P[j][:k+1]
        x = h[-1]
        for a, b in zip(C, g):
            x = (x - a*b)*j % M
            h.append(x)
        g = h
    T[k] = g
print('\n'.join(str(T[k][n]*c9 % M) for n, k in q))
