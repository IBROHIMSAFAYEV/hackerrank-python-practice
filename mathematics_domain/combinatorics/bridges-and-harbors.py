# HackerRank: Bridges and Harbors
# https://www.hackerrank.com/challenges/bridges-and-harbors/problem

import sys
def inverse(a, m):
    if m == 1:
        return 0
    g, x, r, y = a % m, 1, m, 0
    while r:
        q = g // r
        g, r = r, g - q * r
        x, y = y, x - q * y
    return x % m
def binoms(n, kmax, mod, ps):
    # C(n,0..kmax) modulo any mod
    res = [1 % mod]
    ex = [0] * len(ps)
    cur = 1 % mod
    for k in range(1, kmax + 1):
        a = n - k + 1
        if a <= 0:
            res.append(0)
            continue
        b = k
        for i, p in enumerate(ps):
            while a % p == 0:
                a //= p
                ex[i] += 1
            while b % p == 0:
                b //= p
                ex[i] -= 1
        cur = cur * (a % mod) % mod
        if b > 1:
            cur = cur * inverse(b, mod) % mod
        v = cur
        for i, p in enumerate(ps):
            if ex[i]:
                v = v * pow(p, ex[i], mod) % mod
        res.append(v)
    return res
def solve(N, M, K, mod):
    ps = []
    t = mod
    p = 2
    while p * p <= t:
        if t % p == 0:
            ps.append(p)
            while t % p == 0:
                t //= p
        p += 1
    if t > 1:
        ps.append(t)
    n = N - M
    if n == 0:
        return 1 % mod
    S = min(n, M * K)
    # C(s,K) for s in 0..S
    row = [0] * (K + 1)
    row[0] = 1 % mod
    cK = [row[K]]
    for s in range(1, S + 1):
        for j in range(min(s, K), 0, -1):
            row[j] = (row[j] + row[j - 1]) % mod
        cK.append(row[K])
    f = [0] * (S + 1)
    f[0] = 1 % mod
    for m in range(1, M + 1):
        g = [0] * (S + 1)
        g[0] = 1 % mod
        for s in range(S):
            v = g[s]
            if s >= K:
                v -= cK[s] * f[s - K] % mod
            g[s + 1] = m * v % mod
        f = g
    c = binoms(n - 1, S - 1, mod, ps)
    tot = 0
    for s in range(1, S + 1):
        if f[s]:
            tot = (tot + c[s - 1] * f[s] % mod * pow(n, n - s, mod)) % mod
    return tot * binoms(N, M, mod, ps)[M] % mod
data = list(map(int, sys.stdin.read().split()))
for t in range(data[0]):
    print(solve(*data[1 + 4 * t:5 + 4 * t]))
