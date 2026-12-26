# HackerRank: Tree Coordinates

import os, sys
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    g = [[] for _ in range(n + 1)]
    for i in range(2, 2 * n, 2):
        a, b = data[i], data[i + 1]
        g[a].append(b)
        g[b].append(a)
    par = [0] * (n + 1)
    dep = [0] * (n + 1)
    tin = [0] * (n + 1)
    order = []
    st = [1]
    while st:
        v = st.pop()
        tin[v] = len(order)
        order.append(v)
        for u in g[v]:
            if u != par[v]:
                par[u] = v
                dep[u] = dep[v] + 1
                st.append(u)
    # sparse table over parent depths in preorder gives the lca depth
    sp = [[dep[par[v]] for v in order]]
    k = 1
    while 2 * k <= n:
        p = sp[-1]
        sp.append(list(map(min, p, p[k:])))
        k *= 2
    pts = []
    at = [[] for _ in range(n + 1)]
    for i in range(m):
        x, y = data[2 * n + 2 * i], data[2 * n + 2 * i + 1]
        pts.append((dep[x] + dep[y], tin[y]))
        at[x].append(i)
    def dist(i, j):
        w1, a = pts[i]
        w2, b = pts[j]
        if a == b:
            return w1 + w2 - 2 * dep[order[a]]
        if a > b:
            a, b = b, a
        a += 1
        r = sp[(b - a + 1).bit_length() - 1]
        p = r[a]
        q = r[b + 1 - (1 << ((b - a + 1).bit_length() - 1))]
        return w1 + w2 - 2 * (p if p < q else q)
    ans = 0
    def merge(s, t, v):
        # only cross pairs have their x-lca exactly at v
        nonlocal ans
        far = 0
        best = s if s[0] >= t[0] else t
        for i in {s[1], s[2]}:
            for j in {t[1], t[2]}:
                d = dist(i, j)
                if d > far:
                    far = d
                if d > best[0]:
                    best = (d, i, j)
        if far - 2 * dep[v] > ans:
            ans = far - 2 * dep[v]
        return best
    val = [None] * (n + 1)
    for v in reversed(order):
        s = val[v]
        for i in at[v]:
            t = (0, i, i)
            s = merge(s, t, v) if s else t
        if s:
            p = par[v]
            val[p] = merge(val[p], s, p) if val[p] else s
    print(ans, file=open(os.environ['OUTPUT_PATH'], 'w'))
main()
