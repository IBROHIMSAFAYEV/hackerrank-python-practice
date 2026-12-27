# HackerRank: Longest Increasing Subsequence Arrays
# https://www.hackerrank.com/challenges/longest-increasing-subsequence-arrays/problem

import sys
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
q = [(d[i], d[i+1]) for i in range(1, 2*d[0]+1, 2)]
N = max(m for m, n in q)
f = 1
for i in range(1, N+1):
    f = f*i % M
g = [1]*(N+1)
g[N] = pow(f, M-2, M)
for i in range(N, 0, -1):
    g[i-1] = g[i]*i % M
for m, n in q:
    r = n-1
    s = 0
    for a, b in zip(g[:n], g[m-n+1:m+1][::-1]):
        s = (s*r + a*b) % M
    s = s*pow(g[m], M-2, M) % M*pow(r, m-n+1, M) % M
    print((pow(n, m, M) - s) % M)
