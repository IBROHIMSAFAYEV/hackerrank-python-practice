# HackerRank: Favorite sequence

import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    nxt = {}
    deg = {}
    for _ in range(data[0]):
        k = data[p]
        p += 1
        prev = None
        for x in data[p:p + k]:
            if x not in deg:
                deg[x] = 0
                nxt[x] = []
            if prev is not None:
                nxt[prev].append(x)
                deg[x] += 1
            prev = x
        p += k
    # lexicographically smallest topological order
    heap = [x for x in deg if deg[x] == 0]
    heapify(heap)
    out = []
    while heap:
        x = heappop(heap)
        out.append(x)
        for y in nxt[x]:
            deg[y] -= 1
            if deg[y] == 0:
                heappush(heap, y)
    print(*out)


main()
