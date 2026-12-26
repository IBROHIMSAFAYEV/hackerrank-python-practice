# HackerRank: Dijkstra: Shortest Reach 2

import sys
from heapq import heappush, heappop


def main():
    read = sys.stdin.buffer.readline
    for _ in range(int(read())):
        n, m = map(int, read().split())
        adj = [{} for _ in range(n + 1)]
        for _ in range(m):
            u, v, w = map(int, read().split())
            au = adj[u]
            if v not in au or au[v] > w:
                au[v] = w
                adj[v][u] = w
        s = int(read())
        INF = 1 << 60
        dist = [INF] * (n + 1)
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u].items():
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        print(*[dist[i] if dist[i] < INF else -1
                for i in range(1, n + 1) if i != s])


main()
