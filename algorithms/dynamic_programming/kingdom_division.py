# HackerRank: Kingdom Division

import sys
D = list(map(int, sys.stdin.read().split()))
n = D[0]
M = 10**9 + 7
g = [[] for _ in range(n + 1)]
for i in range(n - 1):
    a = D[1 + 2 * i]
    b = D[2 + 2 * i]
    g[a].append(b)
    g[b].append(a)
par = [0] * (n + 1)
order = [1]
for v in order:
    for w in g[v]:
        if w != par[v]:
            par[w] = v
            order.append(w)
un = [1] * (n + 1)
tot = [1] * (n + 1)
for v in reversed(order):
    s = (tot[v] - un[v]) % M
    if v == 1:
        print(2 * s % M)
        break
    p = par[v]
    tot[p] = tot[p] * (2 * s + un[v]) % M
    un[p] = un[p] * s % M
