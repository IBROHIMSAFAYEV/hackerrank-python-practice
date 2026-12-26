# HackerRank: Determining DNA Health

import sys
from bisect import bisect_left, bisect_right
def short_genes(n, genes, health, data, s):
    # every gene is short: extend each start position while it is a prefix of some gene
    where = {}
    for i, g in enumerate(genes):
        t = where.get(g)
        if t is None:
            where[g] = ([i], [0, int(health[i])])
        else:
            t[0].append(i)
            t[1].append(t[1][-1] + int(health[i]))
    pref = {}
    for g in where:
        for j in range(len(g) - 1, 0, -1):
            x = g[:j]
            if x in pref:
                break
            pref[x] = None
    pref.update(where)
    get = pref.get
    res = []
    p = 2 * n + 2
    for _ in range(s):
        a = int(data[p])
        b = int(data[p + 1])
        d = data[p + 2]
        p += 3
        tot = 0
        m = len(d)
        for i in range(m):
            for j in range(i + 1, m + 1):
                t = get(d[i:j], 0)
                if t:
                    L, P = t
                    if L[0] <= b and L[-1] >= a:
                        if L[0] >= a and L[-1] <= b:
                            tot += P[-1]
                        else:
                            tot += P[bisect_right(L, b)] - P[bisect_left(L, a)]
                elif t == 0:
                    break
        res.append(tot)
    print(min(res), max(res))
def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    genes = data[1:n + 1]
    health = data[n + 1:2 * n + 1]
    s = int(data[2 * n + 1])
    if max(map(len, genes)) <= 300:
        short_genes(n, genes, health, data, s)
        return
    code = {chr(97 + i): i for i in range(26)}
    # trie edges live in one dict: node * 26 + letter -> node
    go = {}
    size = 1
    where = {}
    for i, g in enumerate(genes):
        if g in where:
            where[g].append(i)
        else:
            where[g] = [i]
    IDX = [None]
    par = [0]
    let = [0]
    for g, L in where.items():
        v = 0
        for ch in g:
            c = code[ch]
            k = v * 26 + c
            w = go.get(k)
            if w is None:
                w = size
                size += 1
                go[k] = w
                IDX.append(None)
                par.append(v)
                let.append(c)
            v = w
        IDX[v] = L
    PRE = [None] * size
    for v in range(1, size):
        L = IDX[v]
        if L:
            t = 0
            P = [0]
            for i in L:
                t += int(health[i])
                P.append(t)
            PRE[v] = P
    # BFS order
    depth = [0] * size
    for v in range(1, size):
        depth[v] = depth[par[v]] + 1
    order = sorted(range(1, size), key=depth.__getitem__)
    fail = [0] * size
    nxt = [0] * size     # nearest terminal on the proper fail chain
    for v in order:
        p = par[v]
        if p:
            c = let[v]
            f = fail[p]
            while True:
                w = go.get(f * 26 + c)
                if w is not None:
                    fail[v] = w
                    break
                if not f:
                    break
                f = fail[f]
            f = fail[v]
            nxt[v] = f if IDX[f] else nxt[f]
    lo = None
    hi = None
    p = 2 * n + 2
    get = go.get
    for _ in range(s):
        a = int(data[p])
        b = int(data[p + 1])
        d = data[p + 2]
        p += 3
        v = 0
        tot = 0
        for ch in d:
            c = code[ch]
            w = get(v * 26 + c)
            while w is None and v:
                v = fail[v]
                w = get(v * 26 + c)
            v = w or 0
            u = v if IDX[v] else nxt[v]
            while u:
                L = IDX[u]
                if L[0] <= b and L[-1] >= a:
                    P = PRE[u]
                    if L[0] >= a and L[-1] <= b:
                        tot += P[-1]
                    else:
                        tot += P[bisect_right(L, b)] - P[bisect_left(L, a)]
                u = nxt[u]
        if lo is None or tot < lo:
            lo = tot
        if hi is None or tot > hi:
            hi = tot
    print(lo, hi)
main()
