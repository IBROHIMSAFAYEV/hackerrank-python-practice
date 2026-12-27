# HackerRank: Sasha and Swaps
# https://www.hackerrank.com/challenges/sasha-and-swaps/problem

import sys
from math import gcd

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, K, T = d[:3]
    p = [0] + d[3:3+n]
    seen = [False] * (n + 1)
    by = {}
    for i in range(1, n + 1):
        if not seen[i]:
            c = []
            x = i
            while not seen[x]:
                seen[x] = True
                c.append(x)
                x = p[x]
            by.setdefault(len(c), []).append(c)
    groups = []
    need = 0
    flip = -1
    for L, cs in by.items():
        d0 = 1
        t = T
        g = gcd(t, L)
        while g > 1:
            d0 *= g
            t //= g
            g = gcd(t, L)
        if len(cs) % d0:
            print("no solution")
            return
        q = len(cs) // d0
        if L % 2 and T % 2 == 0 and q >= 2:
            flip = len(groups)
        for i in range(q):
            groups.append(cs[i*d0:(i+1)*d0])
        need += q * (d0 * L - 1)
    if (K - need) % 2:
        if flip < 0:
            print("no solution")
            return
        groups[flip] = groups[flip] + groups[flip + 1]
        groups[flip + 1] = []
        need += 1
    if need > K:
        print("no solution")
        return
    out = ["1 2"] * (K - need)
    for g in groups:
        if not g:
            continue
        r = len(g)
        L = len(g[0])
        N = r * L
        big = [0] * N
        st = T % N
        for t in range(r):
            pos = t
            for x in g[t]:
                big[pos] = x
                pos = (pos + st) % N
        for i in range(N - 1):
            out.append("%d %d" % (big[i], big[i+1]))
    print("\n".join(out))

main()
