# HackerRank: Alex vs Fedor

import sys
from math import gcd


def det(a):
    # fraction-free (Bareiss) elimination
    n = len(a)
    sign, prev = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            for i in range(k + 1, n):
                if a[i][k]:
                    a[k], a[i] = a[i], a[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[-1][-1] if n else 1


def trees(nodes, edges):
    # spanning trees of a connected multigraph (matrix-tree theorem)
    idx = {v: i for i, v in enumerate(nodes)}
    k = len(nodes)
    lap = [[0] * k for _ in range(k)]
    for u, v in edges:
        u, v = idx[u], idx[v]
        if u != v:
            lap[u][u] += 1
            lap[v][v] += 1
            lap[u][v] -= 1
            lap[v][u] -= 1
    return det([row[1:] for row in lap[1:]])


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, m = data[0], data[1]
    edges = sorted((data[i + 2], data[i], data[i + 1])
                   for i in range(2, 2 + 3 * m, 3))
    total = trees(range(1, n + 1), [(u, v) for _, u, v in edges])
    comp = list(range(n + 1))
    best = 1
    i = 0
    while i < m:
        j = i
        group = []
        while j < m and edges[j][0] == edges[i][0]:
            u, v = comp[edges[j][1]], comp[edges[j][2]]
            if u != v:
                group.append((u, v))
            j += 1
        i = j
        # contract the components joined by edges of this weight
        root = {}
        for u, v in group:
            root[u] = u
            root[v] = v
        for u, v in group:
            a, b = root[u], root[v]
            if a != b:
                for x in root:
                    if root[x] == a:
                        root[x] = b
        for r in set(root.values()):
            nodes = [x for x in root if root[x] == r]
            best *= trees(nodes, [e for e in group if root[e[0]] == r])
        comp = [root.get(x, x) for x in comp]
    g = gcd(best, total)
    print('%d/%d' % (best // g, total // g))


main()
