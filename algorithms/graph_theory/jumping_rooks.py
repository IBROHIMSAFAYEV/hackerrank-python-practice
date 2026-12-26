# HackerRank: Jumping Rooks

import sys


def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    grid = data[2:2 + n]
    # Every maximal free run of a row or column is a node.  The x-th rook
    # in a run adds x-1 beating pairs: a unit edge of cost x-1.
    adj = [[], []]
    to, cap, cost = [], [], []

    def edge(u, v, w):
        adj[u].append(len(to))
        adj[v].append(len(to) + 1)
        to.extend((v, u))
        cap.extend((1, 0))
        cost.extend((w, -w))

    cell = {}
    for side in range(2):
        for i in range(n):
            cnt = 0
            for j in range(n):
                r, c = (i, j) if side == 0 else (j, i)
                if grid[r][c] != '.':
                    cnt = 0
                    continue
                if cnt == 0:
                    adj.append([])
                v = len(adj) - 1
                if side == 0:
                    edge(0, v, cnt)
                    cell[r, c] = v
                else:
                    edge(v, 1, cnt)
                    edge(cell[r, c], v, 0)
                cnt += 1
    size = len(adj)
    pot = [0] * size
    total = 0
    # primal-dual: raise the potentials, then a max flow over tight edges
    while k:
        # reduced costs are small integers, so Dijkstra uses buckets
        INF = 1 << 30
        dist = [INF] * size
        dist[0] = 0
        buckets = [[0]]
        d = 0
        while d < len(buckets):
            for u in buckets[d]:
                if dist[u] != d:
                    continue
                base = d + pot[u]
                for e in adj[u]:
                    if cap[e]:
                        v = to[e]
                        x = base + cost[e] - pot[v]
                        if x < dist[v]:
                            dist[v] = x
                            while len(buckets) <= x:
                                buckets.append([])
                            buckets[x].append(v)
            if dist[1] == d:
                break
            d += 1
        for v in range(size):
            pot[v] += min(dist[v], dist[1])
        price = pot[1]
        while k:
            level = [-1] * size
            level[0] = 0
            queue = [0]
            for u in queue:
                if u == 1:
                    break
                pu = pot[u]
                for e in adj[u]:
                    v = to[e]
                    if cap[e] and level[v] < 0 and pu + cost[e] == pot[v]:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[1] < 0:
                break
            it = [0] * size
            path = []
            u = 0
            while True:
                if u == 1:
                    for e in path:
                        cap[e] -= 1
                        cap[e ^ 1] += 1
                    total += price
                    k -= 1
                    if k == 0:
                        break
                    path = []
                    u = 0
                    continue
                row = adj[u]
                i = it[u]
                while i < len(row):
                    e = row[i]
                    v = to[e]
                    if (cap[e] and level[v] == level[u] + 1
                            and pot[u] + cost[e] == pot[v]):
                        break
                    i += 1
                it[u] = i
                if i < len(row):
                    path.append(e)
                    u = v
                elif u == 0:
                    break
                else:
                    u = to[path.pop() ^ 1]
                    it[u] += 1
    print(total)


main()
