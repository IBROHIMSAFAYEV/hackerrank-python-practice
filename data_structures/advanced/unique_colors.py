# HackerRank: Unique Colors

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    c = [0] + d[1:n+1]
    g = [[] for _ in range(n + 1)]
    for i in range(n + 1, n + 1 + 2 * (n - 1), 2):
        g[d[i]].append(d[i+1]); g[d[i+1]].append(d[i])
    par = [0] * (n + 1)
    order = []
    st = [1]
    while st:
        v = st.pop()
        order.append(v)
        for u in g[v]:
            if u != par[v]:
                par[u] = v
                st.append(u)
    sz = [1] * (n + 1)
    for v in reversed(order):
        if par[v]:
            sz[par[v]] += sz[v]
    colors = set(c[1:])
    # region k (k<=n): component with top k after deleting colour of par[k]; n+colour: component of the root
    mx = max(colors)
    cs = sz + [n] * (mx + 1)
    cs[0] = 0
    last = [n + x for x in range(mx + 1)]
    reg = [0] * (n + 1)
    st = [1]
    while st:
        v = st.pop()
        if v > 0:
            if par[v]:
                last[c[par[v]]] = v
            r = reg[v] = last[c[v]]
            cs[r] -= sz[v]
            st.append(-v)
            for u in g[v]:
                if u != par[v]:
                    st.append(u)
        else:
            v = -v
            last[c[v]] = reg[v]
    S = [0] * (n + 1)
    S[1] = sum(cs[n + x] for x in colors if x != c[1])
    C = len(colors) * n
    for v in order[1:]:
        p = par[v]
        S[v] = S[p] if c[v] == c[p] else S[p] - cs[reg[v]] + cs[v]
    OUT(chr(10).join([str(C - S[v]) for v in range(1, n + 1)]))
main()
