# HackerRank: Rust & Murderer

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, m = data[p], data[p + 1]
        p += 2
        adj = [()] * (n + 1)
        for i in range(p, p + 2 * m, 2):
            x, y = data[i], data[i + 1]
            if not adj[x]:
                adj[x] = set()
            if not adj[y]:
                adj[y] = set()
            adj[x].add(y)
            adj[y].add(x)
        p += 2 * m
        s = data[p]
        p += 1
        # BFS on the complement graph over the unvisited set
        left = set(range(1, n + 1))
        left.discard(s)
        dist = [0] * (n + 1)
        order = [s]
        for u in order:
            if not left:
                break
            road = adj[u]
            stay = {v for v in left if v in road}
            for v in left:
                if v not in stay:
                    dist[v] = dist[u] + 1
                    order.append(v)
            left = stay
        print(*[dist[i] for i in range(1, n + 1) if i != s])


main()
