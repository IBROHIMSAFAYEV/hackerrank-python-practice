# HackerRank: Jeanie's Route

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    letters = set(data[2:2 + k])
    adj = [[] for _ in range(n + 1)]
    for i in range(2 + k, 2 + k + 3 * (n - 1), 3):
        u, v, d = data[i], data[i + 1], data[i + 2]
        adj[u].append((v, d))
        adj[v].append((u, d))

    def walk(root):
        parent = [0] * (n + 1)
        up = [0] * (n + 1)
        dist = [0] * (n + 1)
        order = [root]
        for u in order:
            for v, d in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    up[v] = d
                    dist[v] = dist[u] + d
                    order.append(v)
        return parent, up, dist, order

    root = data[2]
    parent, up, dist, order = walk(root)
    need = [0] * (n + 1)
    for x in letters:
        need[x] = 1
    total = 0
    for u in reversed(order):
        if need[u] and u != root:
            total += up[u]
            need[parent[u]] = 1
    far = max(letters, key=dist.__getitem__)
    dist = walk(far)[2]
    # every needed road twice, except the longest trip done once
    print(2 * total - max(dist[x] for x in letters))


main()
