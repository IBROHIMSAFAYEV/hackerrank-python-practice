# HackerRank: Going to the Office

import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    end = 2 + 3 * m
    us, vs, ws = data[2:end:3], data[3:end:3], data[4:end:3]
    adj = [[] for _ in range(n)]
    for u, v, w in zip(us, vs, ws):
        adj[u].append((v, w))
        adj[v].append((u, w))
    s, t, q = data[end:end + 3]
    INF = 1 << 60

    def dijkstra(src):
        dist = [INF] * n
        par = [-1] * n
        dist[src] = 0
        heap = [src]
        order = []
        while heap:
            d, u = divmod(heappop(heap), n)
            if d > dist[u]:
                continue
            order.append(u)
            for v, w in adj[u]:
                x = d + w
                if x < dist[v]:
                    dist[v] = x
                    par[v] = u
                    heappush(heap, x * n + v)
        return dist, par, order

    ds, ps, order_s = dijkstra(s)
    dt, pt, order_t = dijkstra(t)
    idx = [-1] * n
    path = []
    if ds[t] < INF:
        v = t
        while v >= 0:
            path.append(v)
            v = ps[v]
        path.reverse()
        for i, v in enumerate(path):
            idx[v] = i

    # where the route from s leaves the main path / the route to t joins it
    def label(par, order):
        res = [-1] * n
        for v in order:
            res[v] = idx[v] if idx[v] >= 0 else res[par[v]]
        return res

    cands = []
    if path:
        leave, join = label(ps, order_s), label(pt, order_t)
        for u, v, w in zip(us, vs, ws):
            if leave[u] < 0:
                continue
            if idx[u] >= 0 and idx[v] >= 0 and abs(idx[u] - idx[v]) == 1:
                continue
            if leave[u] < join[v]:
                cands.append((ds[u] + w + dt[v], leave[u], join[v]))
            if leave[v] < join[u]:
                cands.append((ds[v] + w + dt[u], leave[v], join[u]))
        cands.sort()
    best = [INF] * (len(path) + 1)
    nxt = list(range(len(path) + 1))
    for d, l, r in cands:
        i = l
        while i < r:
            if nxt[i] == i:
                best[i] = d
                nxt[i] = i + 1
                i += 1
            else:
                nxt[i] = nxt[nxt[i]]
                i = nxt[i]
    out = []
    for i in range(end + 3, end + 3 + 2 * q, 2):
        a, b = idx[data[i]], idx[data[i + 1]]
        if a > b:
            a, b = b, a
        d = best[a] if a >= 0 and b == a + 1 else ds[t]
        out.append(str(d) if d < INF else 'Infinity')
    print('\n'.join(out))


main()
