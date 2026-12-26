# HackerRank: Breadth First Search: Shortest Reach

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, m = data[p], data[p + 1]
        p += 2
        adj = [[] for _ in range(n + 1)]
        for i in range(p, p + 2 * m, 2):
            u, v = data[i], data[i + 1]
            adj[u].append(v)
            adj[v].append(u)
        p += 2 * m
        s = data[p]
        p += 1
        dist = [-1] * (n + 1)
        dist[s] = 0
        order = [s]
        for u in order:
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 6
                    order.append(v)
        print(*[dist[i] for i in range(1, n + 1) if i != s])


main()
