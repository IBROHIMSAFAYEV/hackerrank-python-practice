# HackerRank: Hacker Country

import sys
from math import gcd
from operator import add


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    w = [data[1 + i * n:1 + (i + 1) * n] for i in range(n)]
    for i in range(n):
        w[i][i] = 10 ** 9
    # Howard's policy iteration for the minimum mean cycle
    d = [float(min(row)) for row in w]
    nxt = [row.index(min(row)) for row in w]
    while True:
        # best cycle of the current policy graph
        state = [0] * n
        p, q, on = 10 ** 9, 1, 0
        for s in range(n):
            v = s
            while state[v] == 0:
                state[v] = s + 1
                v = nxt[v]
            if state[v] == s + 1:
                total = w[v][nxt[v]]
                length = 1
                u = nxt[v]
                while u != v:
                    total += w[u][nxt[u]]
                    length += 1
                    u = nxt[u]
                if total * q < p * length:
                    p, q, on = total, length, v
        mean = p / q
        back = [[] for _ in range(n)]
        for v in range(n):
            back[nxt[v]].append(v)
        seen = [False] * n
        seen[on] = True
        order = [on]
        for v in order:
            for u in back[v]:
                if not seen[u]:
                    seen[u] = True
                    d[u] = d[v] + w[u][v] - mean
                    order.append(u)
        changed = False
        new = d[:]
        for u in range(n):
            row = list(map(add, w[u], d))
            x = min(row)
            if x - mean < d[u] - 1e-7:
                nxt[u] = row.index(x)
                new[u] = x - mean
                changed = True
        d = new
        if not changed:
            break
    g = gcd(p, q)
    print('%d/%d' % (p // g, q // g))


main()
