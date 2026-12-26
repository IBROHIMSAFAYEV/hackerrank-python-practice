# HackerRank: Ticket to Ride

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    if n == 1:
        OUT(0)
        return
    g = [[] for _ in range(n + 1)]
    p = 1
    for _ in range(n - 1):
        u, v, w = d[p:p+3]
        p += 3
        g[u].append((v, w)); g[v].append((u, w))
    par = [0] * (n + 1)
    pw = [0] * (n + 1)
    tin = [0] * (n + 1)
    sz = [1] * (n + 1)
    order = []
    st = [1]
    dist = [0] * (n + 1)
    while st:
        v = st.pop()
        tin[v] = len(order)
        order.append(v)
        pv = par[v]
        for u, w in g[v]:
            if u != pv:
                par[u] = v; pw[u] = w
                dist[u] = dist[v] + w
                st.append(u)
    for v in reversed(order):
        sz[par[v]] += sz[v]
    end = [tin[v] + sz[v] for v in range(n + 1)]
    m = d[p]; p += 1
    # ev[b]: point changes of the difference array while the first city is inside sub(b)
    ev = [[] for _ in range(n + 1)]
    T = [[] for _ in range(n + 1)]
    for _ in range(m):
        a, b, c = d[p:p+3]
        p += 3
        if tin[a] > tin[b]:
            a, b = b, a
        if tin[b] < end[a]:
            T[b].append((a, c))
        else:
            ev[a].append((tin[b], c)); ev[a].append((end[b], -c))
            ev[b].append((tin[a], c)); ev[b].append((end[a], -c))
    depth = [0] * (n + 1)
    path = [0] * (n + 1)
    base = [0] * (n + 1)
    for v in order:
        if v != 1:
            depth[v] = depth[par[v]] + 1
        path[depth[v]] = v
        for a, c in T[v]:
            u = path[depth[a] + 1]
            ev[v].append((0, c)); ev[v].append((tin[u], -c)); ev[v].append((end[u], c))
            # other orientation: first city outside sub(u), second one in sub(v)
            base[tin[v]] += c; base[end[v]] -= c
            ev[u].append((tin[v], -c)); ev[u].append((end[v], c))
    for v in order:
        w = pw[v]
        e = {}
        if w:
            e[tin[v]] = 2 * w; e[end[v]] = -2 * w
        for i, c in ev[v]:
            e[i] = e.get(i, 0) + c
        ev[v] = [(i, c) for i, c in e.items() if c and i < n]
    N = 1
    while N < n:
        N *= 2
    # tree over the difference array: S = sum, B = best prefix sum
    S = [0] * (2 * N)
    B = [-(1 << 60)] * (2 * N)
    pr = 0
    for i, v in enumerate(order):
        S[N + i] = B[N + i] = base[i] - dist[v] - pr
        pr = -dist[v]
    for i in range(N - 1, 0, -1):
        S[i] = S[2*i] + S[2*i+1]
        x = B[2*i]; y = S[2*i] + B[2*i+1]
        B[i] = x if x > y else y
    def add(i, x):
        if i >= n:
            return
        i += N
        S[i] += x; B[i] += x
        i >>= 1
        while i:
            l = 2 * i
            S[i] += x
            a = B[l]; b = S[l] + B[l+1]
            B[i] = a if a > b else b
            i >>= 1
    BIG = 1 << 50
    def run(excl):
        best = -(1 << 60)
        off = 0
        st = [1]
        while st:
            v = st.pop()
            if v > 0:
                off -= pw[v]
                for i, c in ev[v]:
                    add(i, c)
                if excl:
                    add(tin[v], -BIG); add(tin[v] + 1, BIG)
                x = B[1] + off
                if x > best:
                    best = x
                if excl:
                    add(tin[v], BIG); add(tin[v] + 1, -BIG)
                st.append(-v)
                for u, w in g[v]:
                    if u != par[v]:
                        st.append(u)
            else:
                v = -v
                off += pw[v]
                for i, c in ev[v]:
                    add(i, -c)
        return best
    OUT(max(0, run(False)))
main()
