# HackerRank: Diameter Minimization

def diameter(n, adj):
    # reach[v] = bitset of vertices within t steps of v
    full = (1 << n) - 1
    reach = [1 << v for v in range(n)]
    t = 0
    while any(r != full for r in reach):
        if t > n:
            return n + 1
        nxt = []
        for v in range(n):
            r = reach[v]
            for u in adj[v]:
                r |= reach[u]
            nxt.append(r)
        reach = nxt
        t += 1
    return t


n, m = map(int, input().split())
best = None
for adj in ([[(-v * m - j - 1) % n for j in range(m)] for v in range(n)],
            [[(v * m + j) % n for j in range(m)] for v in range(n)]):
    d = diameter(n, adj)
    if best is None or d < best[0]:
        best = (d, adj)
print(best[0])
for row in best[1]:
    print(*row)
