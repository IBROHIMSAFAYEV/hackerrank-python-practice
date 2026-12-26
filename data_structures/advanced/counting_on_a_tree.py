# HackerRank: Counting On a Tree

import os, sys
from array import array
from itertools import accumulate
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]
    col = [0] + data[2:2 + n]
    adj = [[] for _ in range(n + 1)]
    p = 2 + n
    for _ in range(n - 1):
        a = data[p]
        b = data[p + 1]
        p += 2
        adj[a].append(b)
        adj[b].append(a)
    par = [0] * (n + 1)
    dep = [0] * (n + 1)
    order = [1]
    for v in order:
        for w in adj[v]:
            if w != par[v]:
                par[w] = v
                dep[w] = dep[v] + 1
                order.append(w)
    size = [1] * (n + 1)
    size[0] = 0
    heavy = [0] * (n + 1)
    for v in reversed(order):
        u = par[v]
        size[u] += size[v]
        if not heavy[u] or size[v] > size[heavy[u]]:
            heavy[u] = v
    top = [0] * (n + 1)
    pos = [0] * (n + 1)
    seq = []
    for v in order:
        if v == 1 or heavy[par[v]] != v:
            x = v
            while x:
                top[x] = v
                pos[x] = len(seq)
                seq.append(col[x])
                x = heavy[x]
    # colours used once only pair a node with itself; they are subtracted anyway
    fr = {}
    for c in seq:
        fr[c] = fr.get(c, 0) + 1
    rk = {}
    for c in fr:
        if fr[c] > 1:
            rk[c] = len(rk) + 1
    C = len(rk) + 1
    seq = [rk.get(c, 0) for c in seq]
    Z = [0]
    for c in seq:
        Z.append(Z[-1] + (c > 0))
    B = 512
    nb = n // B
    row = [0] * C
    # G[i][x] = sum over k < x of (occurrences of seq[k] in the first i blocks)
    G = [array('q', [0]) * (n + 1)]
    for b in range(nb):
        for c in seq[b * B:b * B + B]:
            row[c] += 1
        row[0] = 0
        g = array('q', [0])
        g.extend(accumulate(map(row.__getitem__, seq)))
        G.append(g)
    def path(a, b):
        S = []
        while top[a] != top[b]:
            x = top[a]
            y = top[b]
            if dep[x] >= dep[y]:
                S.append((pos[x], pos[a] + 1))
                a = par[x]
            else:
                S.append((pos[y], pos[b] + 1))
                b = par[y]
        a = pos[a]
        b = pos[b]
        S.append((a, b + 1) if a <= b else (b, a + 1))
        full = []
        loose = []
        for l, r in S:
            i = (l + B - 1) // B
            j = r // B
            if i < j:
                full.append((i, j))
                loose += seq[l:i * B]
                loose += seq[j * B:r]
            else:
                loose += seq[l:r]
        return S, full, loose
    t = [0] * C
    out = []
    for _ in range(q):
        S1, F1, L1 = path(data[p], data[p + 1])
        S2, F2, L2 = path(data[p + 2], data[p + 3])
        p += 4
        s = 0
        for i, j in F1:
            gi = G[i]
            gj = G[j]
            for l, r in S2:
                s += gj[r] - gj[l] - gi[r] + gi[l]
        for i, j in F2:
            gi = G[i]
            gj = G[j]
            for l, r in S1:
                s += gj[r] - gj[l] - gi[r] + gi[l]
            for l, r in F1:
                l *= B
                r *= B
                s -= gj[r] - gj[l] - gi[r] + gi[l]
        if L1 and L2:
            if len(L1) > len(L2):
                L1, L2 = L2, L1
            for c in L1:
                t[c] += 1
            t[0] = 0
            s += sum([t[c] for c in L2])
            for c in L1:
                t[c] = 0
        for a, b in S1:
            for c, d in S2:
                if a < d and c < b:
                    # common vertices; those with a unique colour were never counted
                    l = a if a > c else c
                    r = b if b < d else d
                    s -= Z[r] - Z[l]
        out.append(s)
    emit('\n'.join(map(str, out)))
main()
