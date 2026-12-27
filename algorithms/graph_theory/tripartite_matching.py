# HackerRank: Tripartite Matching

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    p = 1
    graphs = []
    for _ in range(3):
        m = data[p]
        p += 1
        adj = {}
        for i in range(p, p + 2 * m, 2):
            u, v = data[i], data[i + 1]
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)
        p += 2 * m
        graphs.append(adj)
    g1, g2, g3 = graphs
    total = 0
    # for every edge (b, c) of G2 count common a; the set intersection
    # walks the smaller side
    for b, cs in g2.items():
        sb = g1.get(b)
        if sb:
            for c in cs:
                sc = g3.get(c)
                if sc:
                    total += len(sb & sc)
    print(total)


main()
