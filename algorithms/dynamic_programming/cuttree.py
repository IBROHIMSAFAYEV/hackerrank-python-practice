# HackerRank: Cut Tree

n, k = map(int, input().split())
g = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
res = 1  # the empty subtree

def go(v, p):
    # d[c]: connected subtrees with top vertex v and c cut edges below
    global res
    d = [1]
    for w in g[v]:
        if w != p:
            c = go(w, v)
            if len(c) < 2:
                c.append(0)
            c[1] += 1
            e = [0] * (len(d) + len(c) - 1)
            for i, x in enumerate(d):
                for j, y in enumerate(c):
                    e[i + j] += x * y
            d = e
    res += sum(d[:max(0, k + 1 - (1 if p else 0))])
    return d

go(1, 0)
print(res)
