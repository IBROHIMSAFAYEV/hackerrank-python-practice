# HackerRank: Taxicab Driver's Problem

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, H, V = data[0], data[1], data[2]
    X = data[3:3 + 2 * n:2]
    Y = data[4:4 + 2 * n:2]
    adj = [[] for _ in range(n)]
    p = 3 + 2 * n
    for _ in range(n - 1):
        a = data[p] - 1
        b = data[p + 1] - 1
        p += 2
        adj[a].append(b)
        adj[b].append(a)
    def good(L):
        # pairs i<j with h_i+h_j <= H and v_i+v_j <= V
        L.sort()
        m = len(L)
        vs = sorted([x[1] for x in L])
        rk = {}
        for i, v in enumerate(vs):
            rk[v] = i + 1
        bit = [0] * (m + 1)
        # largest rank with v <= V - own
        lim = {}
        j = m
        for v in vs:
            t = V - v
            while j and vs[j - 1] > t:
                j -= 1
            lim[v] = j
        res = 0
        i = 0
        for k in range(m - 1, -1, -1):
            h, v = L[k]
            t = H - h
            while i < m and L[i][0] <= t:
                z = rk[L[i][1]]
                while z <= m:
                    bit[z] += 1
                    z += z & -z
                i += 1
            z = lim[v]
            while z:
                res += bit[z]
                z &= z - 1
            if h + h <= H and v + v <= V:
                res -= 1
        return res // 2
    dead = [False] * n
    size = [0] * n
    ok = 0
    st = [0]
    while st:
        r = st.pop()
        order = [(r, -1)]
        for v, q in order:
            for w in adj[v]:
                if w != q:
                    order.append((w, v))
        m = len(order)
        if m == 1:
            continue
        for v, q in order:
            size[v] = 1
        c = r
        for v, q in reversed(order):
            if 2 * size[v] >= m:
                c = v
                break
            size[q] += size[v]
        xc = X[c]
        yc = Y[c]
        A = [(0, 0)]
        for s in adj[c]:
            adj[s].remove(c)
            o = [(s, c, abs(X[s] - xc), abs(Y[s] - yc))]
            for v, q, h, u in o:
                x = X[v]
                y = Y[v]
                for w in adj[v]:
                    if w != q:
                        o.append((w, v, h + abs(X[w] - x), u + abs(Y[w] - y)))
            B = [(h, u) for _, _, h, u in o if h <= H and u <= V]
            A += B
            if len(B) > 1:
                ok -= good(B)
            st.append(s)
        adj[c] = []
        ok += good(A)
    emit(str(n * (n - 1) // 2 - ok))
main()
