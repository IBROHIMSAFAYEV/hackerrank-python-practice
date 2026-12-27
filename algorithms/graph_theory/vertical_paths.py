# HackerRank: Vertical Paths

import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    INF = 1 << 60
    for _ in range(data[0]):
        n, m = data[pos], data[pos + 1]
        pos += 2
        tree = [[] for _ in range(n + 1)]
        for _ in range(n - 1):
            a, b, d = data[pos:pos + 3]
            pos += 3
            tree[a].append((b, d))
            tree[b].append((a, d))
        g = [[] for _ in range(n + 2)]
        to, cap, cost = [], [], []

        def edge(u, v, c, w):
            g[u].append(len(to))
            g[v].append(len(to) + 1)
            to.extend((v, u))
            cap.extend((c, 0))
            cost.extend((w, -w))

        up = [0] * (n + 1)
        order = [1]
        for u in order:
            for v, d in tree[u]:
                if v != up[u]:
                    up[v] = u
                    edge(v, u, d, 0)
                    order.append(v)
        # Take every path first.  Each needs a unit of road capacity from
        # its bottom to its top; dropping it costs c instead.
        total = 0
        need = [0] * (n + 1)
        for _ in range(m):
            u, v, c = data[pos:pos + 3]
            pos += 3
            total += c
            edge(v, u, 1, c)
            need[v] += 1
            need[u] -= 1
        s, t = 0, n + 1
        left = 0
        for v in range(1, n + 1):
            if need[v] > 0:
                edge(s, v, need[v], 0)
                left += need[v]
            elif need[v] < 0:
                edge(v, t, -need[v], 0)
        pot = [0] * (n + 2)
        while left:
            dist = [INF] * (n + 2)
            via = [-1] * (n + 2)
            dist[s] = 0
            heap = [(0, s)]
            while heap:
                d, u = heappop(heap)
                if d > dist[u]:
                    continue
                if u == t:
                    break
                d += pot[u]
                for e in g[u]:
                    if cap[e]:
                        v = to[e]
                        x = d + cost[e] - pot[v]
                        if x < dist[v]:
                            dist[v] = x
                            via[v] = e
                            heappush(heap, (x, v))
            limit = dist[t]
            for v in range(n + 2):
                pot[v] += min(dist[v], limit)
            # push along the shortest path
            f = left
            v = t
            while v != s:
                f = min(f, cap[via[v]])
                v = to[via[v] ^ 1]
            v = t
            while v != s:
                e = via[v]
                cap[e] -= f
                cap[e ^ 1] += f
                v = to[e ^ 1]
            left -= f
            total -= f * (pot[t] - pot[s])
        print(total)


main()
