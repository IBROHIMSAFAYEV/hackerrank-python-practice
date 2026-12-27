# HackerRank: Choose and Calculate
# https://www.hackerrank.com/challenges/choose-and-calculate/problem

import sys
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
n, k = d[0], d[1]
a = sorted(d[2:2+n])
f = [1]*(n+1)
for i in range(1, n+1):
    f[i] = f[i-1]*i % M
g = [1]*(n+1)
g[n] = pow(f[n], M-2, M)
for i in range(n, 0, -1):
    g[i-1] = g[i]*i % M
r = k-1
c = [f[i]*g[r] % M*g[i-r] % M if i >= r else 0 for i in range(n)]
print(sum(a[i]*(c[i]-c[n-1-i]) for i in range(n)) % M)
