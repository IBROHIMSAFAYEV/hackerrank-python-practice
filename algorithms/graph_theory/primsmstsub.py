# HackerRank: Prim's (MST) : Special Subtree

import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    for i in range(2, 2 + 3 * m, 3):
        u, v, w = data[i], data[i + 1], data[i + 2]
        adj[u].append((w, v))
        adj[v].append((w, u))
    seen = [False] * (n + 1)
    heap = [(0, data[2 + 3 * m])]
    total = 0
    while heap:
        w, u = heappop(heap)
        if seen[u]:
            continue
        seen[u] = True
        total += w
        for e in adj[u]:
            if not seen[e[1]]:
                heappush(heap, e)
    print(total)


main()
