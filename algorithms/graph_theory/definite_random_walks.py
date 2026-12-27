# HackerRank: Definite Random Walks

import sys
import decimal
from operator import mul

M = 998244353
decimal.setcontext(decimal.Context(prec=decimal.MAX_PREC, Emax=decimal.MAX_EMAX,
                                   Emin=decimal.MIN_EMIN,
                                   traps=[decimal.Inexact]))
D = decimal.Decimal


def conv(a, b, digits=23):
    """Product of two polynomials (not reduced modulo M)."""
    la, lb = len(a), len(b)
    if la > lb:
        a, b, la, lb = b, a, lb, la
    size = la + lb - 1
    if la <= 24:
        res = [0] * size
        for i, x in enumerate(a):
            if x:
                res[i:i + lb] = [r + x * y for r, y in zip(res[i:i + lb], b)]
        return res
    f = '%0' + str(digits) + 'd'
    x = D((f * la) % tuple(reversed(a)))
    y = x if a is b else D((f * lb) % tuple(reversed(b)))
    s = format(x * y, 'f').zfill(size * digits)
    return [int(s[i:i + digits])
            for i in range((size - 1) * digits, -1, -digits)]


def power(base, k, fold):
    res = None
    while True:
        if k & 1:
            res = base if res is None else fold(conv(res, base))
        k >>= 1
        if not k:
            return res
        base = fold(conv(base, base))


def correlate(cnt, kernel, size):
    """[sum_b cnt[b] * kernel[a + b] for a < size]"""
    lb = len(cnt)
    if lb <= 60 or size <= 60:
        return [sum(map(mul, cnt, kernel[a:a + lb])) % M for a in range(size)]
    c = conv(cnt[::-1], kernel[:size + lb - 1], 15)
    return [x % M for x in c[lb - 1:lb - 1 + size]]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, k = data[:3]
    par = [x - 1 for x in data[3:3 + n]]
    p = data[3 + n:3 + n + m]
    top = n + 2

    def cut(c):
        return [x % M for x in c[:top]]
    q = power(p[:top], k, cut)
    q += [0] * (top - len(q))

    # cycles
    indeg = [0] * n
    for x in par:
        indeg[x] += 1
    order = [v for v in range(n) if not indeg[v]]
    for v in order:
        x = par[v]
        indeg[x] -= 1
        if not indeg[x]:
            order.append(x)
    children = [[] for _ in range(n)]
    for v in order:
        children[par[v]].append(v)
    ans = [0] * n
    wrapped = {}
    comps = []
    size = [0] * n
    for s in range(n):
        if not indeg[s]:
            continue
        cyc = []
        v = s
        while indeg[v]:
            indeg[v] = 0
            cyc.append(v)
            v = par[v]
        c = len(cyc)
        # E[e] = number of fields with depth - position + c = e
        E = [0] * (c + 1)
        nodes = cyc[::-1]       # every node after its successor
        for r in range(c):
            layer = [cyc[r]]
            e = c - r
            while layer:
                if e == len(E):
                    E.append(0)
                E[e] += len(layer)
                e += 1
                layer = [y for x in layer for y in children[x]]
                nodes += layer
        # par edges point to the successor; cut the cycle after its last node
        par[cyc[-1]] = -1
        comps.append(nodes)
        if c not in wrapped:
            f = [sum(p[i::c]) % M for i in range(c)]

            def wrap(a, c=c):
                return [sum(a[i::c]) % M for i in range(c)]
            wrapped[c] = power(f, k, wrap)
        G = wrapped[c][:]
        for i in range(c, len(E) + c):
            G.append((G[i - c] - q[i - c]) % M)
        for v, x in zip(cyc, correlate(E, G, c)):
            ans[v] += x

    # sum of q[distance] over all fields leading to v, by centroids
    label = [0] * n
    while comps:
        nodes = comps.pop()
        total = len(nodes)
        if total <= 24:
            for u in nodes:
                v = u
                d = 0
                while v >= 0:
                    ans[v] += q[d]
                    d += 1
                    v = par[v]
            continue
        for v in nodes:
            size[v] = 1
        for i in range(total - 1, 0, -1):
            v = nodes[i]
            size[par[v]] += size[v]
        best = total + 1
        for v in nodes:
            if best > size[v] and 2 * size[v] >= total:
                best = size[v]
                cen = v
        for v in nodes:
            label[v] = -1
        # descendants of the centroid, split by child
        label[cen] = 0
        depth = size            # reuse
        depth[cen] = 0
        cnt = [1]
        parts = []
        rest = []
        kids = []
        for v in nodes:
            x = par[v]
            if v == cen:
                continue
            if x < 0 or label[x] < 0:
                rest.append(v)
                continue
            d = depth[x] + 1
            depth[v] = d
            if d == len(cnt):
                cnt.append(1)
            else:
                cnt[d] += 1
            if x == cen:
                label[v] = len(parts) + 1
                parts.append([v])
                kids.append(v)
            else:
                label[v] = label[x]
                parts[label[x] - 1].append(v)
        up = []
        v = cen
        while v >= 0:
            up.append(v)
            v = par[v]
        for v, x in zip(up, correlate(cnt, q, len(up))):
            ans[v] += x
        for v in kids:
            par[v] = -1
        comps += parts
        if rest:
            comps.append(rest)
    inv = pow(n, M - 2, M)
    print('\n'.join(str(x % M * inv % M) for x in ans))


main()
