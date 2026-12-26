# HackerRank: Deforestation

for _ in range(int(input())):
    n = int(input())
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        a, b = map(int, input().split())
        adj[a].append(b)
        adj[b].append(a)
    par = [0] * (n + 1)
    order = [1]
    for v in order:
        for u in adj[v]:
            if u != par[v]:
                par[u] = v
                order.append(u)
    g = [0] * (n + 1)
    for v in reversed(order[1:]):
        g[par[v]] ^= g[v] + 1
    print('Alice' if g[1] else 'Bob')
