# HackerRank: Roads in HackerLand

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    edges = [None] * m
    for i in range(2, 2 + 3 * m, 3):
        edges[data[i + 2]] = (data[i], data[i + 1])
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # Distinct powers of two: every shortest path lies in the MST.
    tree = [[] for _ in range(n + 1)]
    for c, (a, b) in enumerate(edges):
        x, y = find(a), find(b)
        if x != y:
            parent[x] = y
            tree[a].append((b, c))
            tree[b].append((a, c))
    up = [(0, 0)] * (n + 1)
    order = [1]
    for u in order:
        for v, c in tree[u]:
            if v != up[u][0]:
                up[v] = (u, c)
                order.append(v)
    size = [1] * (n + 1)
    coef = [0] * (m + 60)
    for v in reversed(order[1:]):
        u, c = up[v]
        size[u] += size[v]
        coef[c] = size[v] * (n - size[v])
    bits = []
    carry = 0
    for x in coef:
        carry += x
        bits.append('01'[carry & 1])
        carry >>= 1
    print(''.join(reversed(bits)).lstrip('0') or '0')


main()
