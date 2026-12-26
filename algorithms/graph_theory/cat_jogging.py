# HackerRank: Jogging Cats

import sys
from bisect import bisect_left
from collections import Counter


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    deg = Counter(data[2:2 + 2 * m])
    rank = [0] * (n + 1)
    for i, v in enumerate(sorted(deg, key=deg.get)):
        rank[v] = i
    adj = [[] for _ in range(n)]
    for i in range(2, 2 + 2 * m, 2):
        a, b = rank[data[i]], rank[data[i + 1]]
        adj[a].append(b)
        adj[b].append(a)
    for a in adj:
        a.sort()
    # Count every 4-cycle at its highest-ranked corner u: pairs of
    # two-step walks u - v - w with v and w below u.
    total = 0
    for u in range(n):
        walks = []
        for v in adj[u]:
            if v >= u:
                break
            row = adj[v]
            walks += row[:bisect_left(row, u)]
        if len(walks) > 1:
            total += sum(c * (c - 1) for c in Counter(walks).values())
    print(total // 2)


main()
