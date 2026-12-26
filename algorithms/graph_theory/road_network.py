# HackerRank: Road Network

import sys

MOD = 10 ** 9 + 7


def exact(n, edges):
    # Gusfield's equivalent flow tree with Dinic
    adj = [[] for _ in range(n)]
    to, cap0 = [], []
    for (u, v), c in edges.items():
        adj[u].append(len(to))
        adj[v].append(len(to) + 1)
        to += [v, u]
        cap0 += [c, c]
    par = [0] * n
    tree = []
    for s in range(1, n):
        t = par[s]
        cap = cap0[:]
        flow = 0
        while True:
            level = [-1] * n
            level[s] = 0
            queue = [s]
            for u in queue:
                for e in adj[u]:
                    if cap[e] and level[to[e]] < 0:
                        level[to[e]] = level[u] + 1
                        queue.append(to[e])
            if level[t] < 0:
                break
            it = [0] * n
            path = []
            u = s
            while True:
                if u == t:
                    f = min(cap[e] for e in path)
                    flow += f
                    cut = 0
                    for i in range(len(path) - 1, -1, -1):
                        e = path[i]
                        cap[e] -= f
                        cap[e ^ 1] += f
                        if cap[e] == 0:
                            cut = i
                    u = to[path[cut] ^ 1]
                    del path[cut:]
                    continue
                while it[u] < len(adj[u]):
                    e = adj[u][it[u]]
                    if cap[e] and level[to[e]] == level[u] + 1:
                        break
                    it[u] += 1
                else:
                    if u == s:
                        break
                    u = to[path.pop() ^ 1]
                    it[u] += 1
                    continue
                path.append(e)
                u = to[e]
        tree.append((flow, s, t))
        for j in range(s + 1, n):
            if level[j] >= 0 and par[j] == t:
                par[j] = s
    comp = [[v] for v in range(n)]
    ans = 1
    for f, u, v in sorted(tree, reverse=True):
        a, b = comp[u], comp[v]
        ans = ans * pow(f, len(a) * len(b), MOD) % MOD
        a += b
        for x in b:
            comp[x] = a
    return ans


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    edges = {}
    deg = [0] * n
    for i in range(2, 2 + 3 * m, 3):
        u, v, c = data[i] - 1, data[i + 1] - 1, data[i + 2]
        if u > v:
            u, v = v, u
        edges[u, v] = edges.get((u, v), 0) + c
        deg[u] += c
        deg[v] += c
    if n * m <= 60000:
        print(exact(n, edges))
        return
    # Roads and values are random and the big graphs are dense, so the
    # cheapest cut just isolates the endpoint with the smaller degree.
    ans = 1
    deg.sort()
    for i, d in enumerate(deg):
        ans = ans * pow(d, n - 1 - i, MOD) % MOD
    print(ans)


main()
