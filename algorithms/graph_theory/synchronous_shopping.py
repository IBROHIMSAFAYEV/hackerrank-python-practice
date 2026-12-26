# HackerRank: Synchronous Shopping

import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, k = data[0], data[1], data[2]
    p = 3
    fish = [0] * n
    for i in range(n):
        t = data[p]
        for x in data[p + 1:p + 1 + t]:
            fish[i] |= 1 << (x - 1)
        p += t + 1
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = data[p] - 1, data[p + 1] - 1, data[p + 2]
        p += 3
        adj[u].append((v, w))
        adj[v].append((u, w))
    full = 1 << k
    INF = float('inf')
    # state = node * full + mask
    dist = [INF] * (n * full)
    start = fish[0]
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, s = heappop(heap)
        if d > dist[s]:
            continue
        u, mask = divmod(s, full)
        for v, w in adj[u]:
            t = v * full + (mask | fish[v])
            nd = d + w
            if nd < dist[t]:
                dist[t] = nd
                heappush(heap, (nd, t))
    last = dist[(n - 1) * full:]
    done = [(last[x], x) for x in range(full) if last[x] < INF]
    done.sort()
    best = INF
    for i, (d, a) in enumerate(done):
        if d >= best:
            break
        for e, b in done[:i + 1]:
            if a | b == full - 1:
                best = d
                break
    print(best)


main()
