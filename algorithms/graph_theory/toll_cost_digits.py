# HackerRank: Toll Cost Digits

import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    for i in range(2, 2 + 3 * m, 3):
        x, y, r = data[i], data[i + 1], data[i + 2] % 10
        adj[x].append((y, r))
        adj[y].append((x, -r))
    pot = [-1] * (n + 1)
    ans = [0] * 10
    for s in range(1, n + 1):
        if pot[s] >= 0:
            continue
        pot[s] = 0
        order = [s]
        g = 10  # all closed walks cost multiples of g (mod 10)
        cnt = [0] * 10
        for u in order:
            pu = pot[u]
            cnt[pu] += 1
            for v, r in adj[u]:
                if pot[v] < 0:
                    pot[v] = (pu + r) % 10
                    order.append(v)
                else:
                    g = gcd(g, pu + r - pot[v])
        for a in range(10):
            for b in range(10):
                pairs = cnt[a] * cnt[b]
                if a == b:
                    pairs -= cnt[a]
                if pairs:
                    for t in range(0, 10, g):
                        ans[(b - a + t) % 10] += pairs
    print(*ans, sep=chr(10))


main()
