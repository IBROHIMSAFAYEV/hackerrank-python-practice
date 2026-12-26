# HackerRank: Balanced Forest

import os, sys
from bisect import bisect_left, bisect_right
def solve(n, c, g):
    par = [0] * (n + 1)
    order = []
    st = [1]
    tin = [0] * (n + 1)
    while st:
        v = st.pop()
        tin[v] = len(order)
        order.append(v)
        for u in g[v]:
            if u != par[v]:
                par[u] = v
                st.append(u)
    s = [0] + c
    size = [1] * (n + 1)
    for v in reversed(order):
        s[par[v]] += s[v]
        size[par[v]] += size[v]
    S = s[1]
    pos = {}
    for v in order:
        pos.setdefault(s[v], []).append(tin[v])
    def inside(x, v):
        p = pos.get(x)
        if not p:
            return 0
        return bisect_left(p, tin[v] + size[v]) - bisect_left(p, tin[v])
    def above(x, v):
        p = pos.get(x)
        if not p:
            return False
        i = bisect_right(p, tin[v]) - 1
        if i < 0:
            return False
        u = order[p[i]]
        return u != v and tin[v] < tin[u] + size[u]
    best = -1
    for v in order[1:]:
        T = s[v]
        if 2 * T <= S <= 3 * T and (best < 0 or 3 * T - S < best):
            x = S - 2 * T
            if (x == 0 or len(pos[T]) > 1 or above(2 * T, v) or above(S - T, v)
                    or len(pos.get(x, ())) > inside(x, v)):
                best = 3 * T - S
        T = S - s[v]
        if 2 * T <= S <= 3 * T and (best < 0 or 3 * T - S < best):
            x = S - 2 * T
            if x == 0 or inside(x, v):
                best = 3 * T - S
    return best
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        n = data[p]
        c = data[p + 1:p + 1 + n]
        p += 1 + n
        g = [[] for _ in range(n + 1)]
        for _ in range(n - 1):
            a, b = data[p], data[p + 1]
            g[a].append(b)
            g[b].append(a)
            p += 2
        out.append(solve(n, c, g))
    print('\n'.join(map(str, out)), file=open(os.environ['OUTPUT_PATH'], 'w'))
main()
