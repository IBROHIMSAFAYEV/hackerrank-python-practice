# HackerRank: Journey Scheduling

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    p = 2
    for _ in range(n - 1):
        x, y = data[p], data[p + 1]
        p += 2
        adj[x].append(y)
        adj[y].append(x)

    def bfs(s):
        dist = [-1] * (n + 1)
        dist[s] = 0
        order = [s]
        for u in order:
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    order.append(v)
        return order[-1], dist

    a, _ = bfs(1)
    b, da = bfs(a)
    _, db = bfs(b)
    diam = da[b]
    # After the first move Fedya is always at an end of a diameter.
    for _ in range(m):
        v, k = data[p], data[p + 1]
        p += 2
        print(max(da[v], db[v]) + (k - 1) * diam)


main()
