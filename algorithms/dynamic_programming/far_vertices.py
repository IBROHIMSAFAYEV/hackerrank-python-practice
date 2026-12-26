# HackerRank: Far Vertices

n, k = map(int, input().split())
g = [[] for _ in range(n + 1)]
E = []
for _ in range(n - 1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
    E.append((a, b))

def count(src, r):
    # vertices within distance r of the sources
    seen = set(src)
    cur = list(src)
    for _ in range(r):
        nxt = []
        for v in cur:
            for w in g[v]:
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        cur = nxt
    return len(seen)

# a kept set of diameter k is a ball around a vertex (k even) or an edge (k odd)
if k % 2 == 0:
    best = max(count([v], k // 2) for v in range(1, n + 1))
else:
    best = max(count(e, k // 2) for e in E)
print(n - best)
