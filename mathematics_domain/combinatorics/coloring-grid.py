# HackerRank: Coloring Grid
# https://www.hackerrank.com/challenges/coloring-grid/problem

import sys
M = 10**9 + 7

def canon(t):
    d = {}
    return tuple([d.setdefault(x, len(d)) for x in t])

def values(m):
    # colourings of the i x m grid (i <= m) for K = 0 .. m*m
    n = m * m + 1
    R = range(n)
    st = {(): [1] * n}
    res = {}
    memo = {}
    for i in range(m):
        for j in range(m):
            nd = {}
            for s, v in st.items():
                b = len(set(s))
                left = s[-1] if j else -1
                up = s[0] if i else -1
                base = s[1:] if len(s) == m else s
                for c in range(b + 1):
                    if c == left or c == up:
                        continue
                    t = base + (c,)
                    if t not in memo:
                        memo[t] = canon(t)
                    t = memo[t]
                    if t not in nd:
                        nd[t] = [0] * n
                    w = nd[t]
                    if c < b:
                        for k in R:
                            w[k] += v[k]
                    else:
                        for k in range(b + 1, n):
                            w[k] += v[k] * (k - b)
            for w in nd.values():
                for k in R:
                    w[k] %= M
            st = nd
        res[i + 1] = [sum(v[k] for v in st.values()) % M for k in R]
    return res

def interp(d):
    n = len(d)
    f = 1
    res = [0] * n
    basis = [1]
    for i in range(n):
        if i:
            f = f * i % M
        q = d[0] * pow(f, M-2, M) % M
        d = [(d[k+1] - d[k]) % M for k in range(len(d) - 1)]
        for k, b in enumerate(basis):
            res[k] = (res[k] + q * b) % M
        nb = [0] * (len(basis) + 1)
        for k, b in enumerate(basis):
            nb[k+1] = (nb[k+1] + b) % M
            nb[k] = (nb[k] - i * b) % M
        basis = nb
    return res

def main():
    d = list(map(int, sys.stdin.read().split()))
    V = {}
    P = {}
    out = []
    for i in range(d[0]):
        n, m, k = d[3*i+1:3*i+4]
        if n > m:
            n, m = m, n
        if (n, m) not in P:
            if m not in V:
                V[m] = values(m)
            P[n, m] = interp(V[m][n][:n*m+1])[::-1]
        k %= M
        r = 0
        for c in P[n, m]:
            r = (r * k + c) % M
        out.append(r)
    print("\n".join(map(str, out)))
main()
