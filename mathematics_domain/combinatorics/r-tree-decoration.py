# HackerRank: Robanukkah Tree
# https://www.hackerrank.com/challenges/r-tree-decoration/problem

import sys

def main():
    M = 10**9 + 9
    d = list(map(int, sys.stdin.read().split()))
    N, K, T = d[:3]
    fs = d[3:3+T]
    par = [0, 0] + d[3+T:3+T+N-1]
    cyc = {   # (number of rotations, cycles on faces)
        4: [(1, 4), (11, 2)],
        6: [(1, 6), (12, 3), (3, 4), (8, 2)],
        8: [(1, 8), (6, 2), (17, 4)],
        12: [(1, 12), (44, 4), (15, 6)],
        20: [(1, 20), (24, 4), (20, 8), (15, 10)],
    }

    def binom(n, k):
        if n < k:
            return 0
        r = 1
        for i in range(k):
            r = r * (n - i) // (i + 1)
        return r
    g = []
    for f in fs:
        order = sum(c for c, _ in cyc[f])
        col = [sum(c * x**e for c, e in cyc[f]) // order for x in range(f + 1)]
        g.append([0] + [sum((-1)**(s-j) * binom(s, j) * col[j] for j in range(s + 1)) % M
                        for s in range(1, f + 1)])
    W = [[binom(K - s, z) % M for z in range(21)] for s in range(21)]

    def up(v):
        # contribution of a child to its parent
        r = [[0] * len(x) for x in g]
        for s in range(1, 21):
            w = W[s]
            tot = 0
            own = []
            for x in v:
                a = 0
                for z in range(1, len(x)):
                    a += w[z] * x[z] % M
                own.append(a)
                tot += a
            for t in range(T):
                if s < len(r[t]):
                    r[t][s] = (tot - own[t]) % M
        return r

    def mul(a, b):
        return [[x * y % M for x, y in zip(p, q)] for p, q in zip(a, b)]

    children = [[] for _ in range(N + 1)]
    for v in range(2, N + 1):
        children[par[v]].append(v)
    order = [1]
    for v in order:
        order.extend(children[v])
    leaf = up(g)
    acc = [None] * (N + 1)
    for v in reversed(order):
        res = g if acc[v] is None else mul(acc[v], g)
        if v == 1:
            print(sum(W[0][z] * x[z] for x in res for z in range(1, len(x))) % M)
            break
        u = leaf if acc[v] is None else up(res)
        p = par[v]
        acc[p] = u if acc[p] is None else mul(acc[p], u)
        acc[v] = None

main()
