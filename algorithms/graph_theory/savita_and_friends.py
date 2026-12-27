# HackerRank: Savita And Friends

import sys
from heapq import heappush, heappop


def dijkstra(s, adj, n):
    dist = [1 << 60] * (n + 1)
    dist[s] = 0
    big = n + 1
    heap = [s]
    while heap:
        d, u = divmod(heappop(heap), big)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            x = d + w
            if x < dist[v]:
                dist[v] = x
                heappush(heap, x * big + v)
    return dist


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, m, k = data[p:p + 3]
        p += 3
        adj = [[] for _ in range(n + 1)]
        for i in range(p, p + 3 * m, 3):
            u, v, w = data[i], data[i + 1], data[i + 2]
            adj[u].append((v, w))
            adj[v].append((u, w))
        a, b, l = data[p + 3 * k - 3:p + 3 * k]
        p += 3 * m
        da, db = dijkstra(a, adj, n), dijkstra(b, adj, n)
        order = sorted(zip(da[1:], db[1:]), reverse=True)
        # A friend is min(da + x, db + l - x) away from the point at x;
        # everything below is doubled to stay in integers.
        best = (2 * order[0][0], 0)
        top = order[0][1]
        for x, y in order:
            if y > top:
                best = min(best, (top + l + x, top + l - x))
                top = y
        best = min(best, (2 * top, 2 * l))
        print('%d.%d0000 %d.%d0000' % (best[1] // 2, best[1] % 2 * 5,
                                       best[0] // 2, best[0] % 2 * 5))


main()
