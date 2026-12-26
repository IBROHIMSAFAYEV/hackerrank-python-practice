# HackerRank: TBS Problem

import sys
import time
from math import hypot
from heapq import heapify, heappop, heappush
def main():
    t0 = time.time()
    LIM = 6.0
    data = sys.stdin.read().split()
    n = int(data[0])
    C = float(data[1])
    D = float(data[2])
    X = list(map(int, data[3:3 + 3 * n:3]))
    Y = list(map(int, data[4:4 + 3 * n:3]))
    P = list(map(int, data[5:5 + 3 * n:3]))
    if n > 20000:
        LIM = 6.0
    B = n // 10
    rad = [hypot(x, y) for x, y in zip(X, Y)]
    byp = [i for i in sorted(range(n), key=lambda i: -P[i]) if rad[i] > 0]
    fac = [D ** k for k in range(12)]
    def dist(i, j):
        return hypot(X[i] - X[j], Y[i] - Y[j])
    def rcost(r):
        if not r:
            return 0.0
        m = len(r)
        s = rad[r[0]] * (1 + C * m)
        a = r[0]
        for b in r[1:]:
            m -= 1
            s += dist(a, b) * (1 + C * m)
            a = b
        return s + rad[a]
    def order(routes):
        routes = [r for r in routes if r]
        routes.sort(key=lambda r: -sum(P[i] for i in r) / len(r))
        return routes
    def total(routes):
        s = 0.0
        c = 0
        for r in routes:
            s -= rcost(r)
            for i in r:
                s += P[i] * fac[c // B]
                c += 1
        for r in reversed(routes):
            if r:
                s += rad[r[-1]]
                break
        return s
    def cleanup(routes):
        for _ in range(4):
            c = 0
            out = []
            changed = False
            for r in routes:
                f = fac[c // B]
                r = r[:]
                while r:
                    base = rcost(r)
                    bg = 0.0
                    bi = -1
                    if len(r) > 1:
                        for q in range(len(r)):
                            g = base - rcost(r[:q] + r[q + 1:]) - P[r[q]] * f
                            if g > bg:
                                bg = g
                                bi = q
                    if bi < 0:
                        break
                    del r[bi]
                    changed = True
                if r and sum(P[i] for i in r) * f > rcost(r):
                    out.append(r)
                    c += len(r)
                else:
                    changed = True
            routes = out
            if not changed or time.time() - t0 > LIM + 0.7:
                break
        return routes
    def build(sel, K, limit):
        ns = len(sel)
        if not ns:
            return []
        xs = [X[i] for i in sel]
        ys = [Y[i] for i in sel]
        area = max(1.0, (max(xs) - min(xs) + 1.0) * (max(ys) - min(ys) + 1.0))
        cs = max(1.0, (area * (1.0 if ns > 5000 else 2.0) / ns) ** 0.5)
        grid = {}
        for i in sel:
            grid.setdefault((int(X[i] // cs), int(Y[i] // cs)), []).append(i)
        route = {i: [i] for i in sel}
        heads = {i: i for i in sel}
        length = {i: rad[i] for i in sel}
        tail = {i: i for i in sel}
        size = {i: 1 for i in sel}
        def delta(a, b):
            m = size[b]
            w = 1 + C * m
            return C * m * length[a] + dist(a, b) * w - rad[a] - rad[b] * w
        c1 = 1 + C
        heap = []
        full = ns <= 60
        for i in sel:
            if full:
                nb = sel
            else:
                gx = int(X[i] // cs)
                gy = int(Y[i] // cs)
                nb = []
                for u in range(gx - 1, gx + 2):
                    for v in range(gy - 1, gy + 2):
                        nb += grid.get((u, v), ())
            c = []
            xi = X[i]
            yi = Y[i]
            ri = (C - 1) * rad[i]
            for j in nb:
                if j != i:
                    d = hypot(xi - X[j], yi - Y[j]) * c1 + ri - rad[j] * c1
                    if d < 0:
                        c.append((d, i, j))
            c.sort()
            heap += c[:K]
            if time.time() > limit:
                break
        heapify(heap)
        first_of = {i: i for i in sel}
        isfirst = set(sel)
        islast = set(sel)
        nxt = {}
        while heap:
            d, a, b = heappop(heap)
            if a not in islast or b not in isfirst or first_of[a] == b:
                continue
            e = delta(a, b)
            if e >= 0:
                continue
            if e > d + 1e-9:
                heappush(heap, (e, a, b))
                continue
            nxt[a] = b
            islast.discard(a)
            isfirst.discard(b)
            f = first_of[a]
            t = tail[b]
            tail[f] = t
            first_of[t] = f
            size[f] = size[f] + size[b]
            length[t] = length[a] + dist(a, b) + length[t] - rad[b]
        res = []
        for f in isfirst:
            r = [f]
            while r[-1] in nxt:
                r.append(nxt[r[-1]])
            res.append(r)
        return res
    def select(share, ext):
        sel = []
        c = 0
        for i in byp:
            if c // B > 10:
                break
            if P[i] * fac[c // B] > rad[i] * (C + share) + ext:
                sel.append(i)
                c += 1
        return sel
    best = []
    bv = 0.0
    if n > 20000:
        g0 = 10 if D < 0.9 else 3
        plans = [(0.5, g0, 5), (0.8, 10 if g0 == 3 else 5, 5), (0.3, g0, 5)]
    else:
        plans = [(s, g, 14) for s in (0.4, 0.8, 1.3) for g in (1, 3, 10, 5, 20)]
    ext = 0.0
    took = 0.0
    if n > 50000:
        plans = plans[:1]
    for share, g, K in plans:
        t1 = time.time()
        if best and t1 - t0 + took * 1.1 > LIM:
            break
        sel = select(share, ext)
        sz = max(1, -(-n // g))
        routes = []
        for s in range(0, len(sel), sz):
            routes += build(sel[s:s + sz], K, t0 + LIM)
        routes = cleanup(order(routes))
        v = total(routes)
        if v > bv:
            bv = v
            best = routes
        took = max(took, time.time() - t1)
    import random
    if n <= 3000:
        kn = min(n - 1, 12)
        near = []
        for i in range(n):
            near.append(sorted(range(n), key=lambda j: (X[i] - X[j]) ** 2 + (Y[i] - Y[j]) ** 2)[1:kn + 1] if n <= 1000 else None)
        cur = best
        where = {}
        for r in cur:
            for i in r:
                where[i] = r
        start = {}
        def refresh():
            c = 0
            start.clear()
            for r in cur:
                start[id(r)] = c
                c += len(r)
        refresh()
        cv = bv
        T0 = 0.02 * bv / max(1, len(where)) + 0.01
        it = 0
        while time.time() - t0 < LIM:
            it += 1
            i = random.randrange(n)
            if rad[i] == 0:
                continue
            src = where.get(i)
            snap = None
            gain = 0.0
            changed = []
            if src is not None:
                p = src.index(i)
                old = src[:]
                gain = rcost(old)
                del src[p]
                gain -= rcost(src)
                gain -= P[i] * fac[(start[id(src)] + p) // B]
                changed.append((src, old))
            action = random.random()
            tgt = None
            if src is None or action < 0.8:
                if near[i] is not None and random.random() < 0.8:
                    j = random.choice(near[i])
                    tgt = where.get(j)
                elif cur:
                    tgt = random.choice(cur)
                new = random.random() < 0.05
                if new or tgt is None:
                    tgt = None
                    pos = random.randint(0, len(cur))
                    g = -rad[i] * (2 + C)
                    q = start[id(cur[pos])] if pos < len(cur) else sum(map(len, cur))
                    g += P[i] * fac[min(q // B, 11)]
                else:
                    base = rcost(tgt)
                    g = -1e18
                    st = start[id(tgt)]
                    for q in range(len(tgt) + 1):
                        z = base - rcost(tgt[:q] + [i] + tgt[q:]) + P[i] * fac[min((st + q) // B, 11)]
                        if z > g:
                            g = z
                            qq = q
                gain += g
                ins = True
            else:
                ins = False
            if gain > -3 * T0:
                if ins:
                    if tgt is None:
                        nr = [i]
                        cur.insert(pos, nr)
                    else:
                        tgt.insert(qq, i)
                nv = total(cur)
                T = T0 * max(0.0, 1 - (time.time() - t0) / LIM) + 1e-6
                if nv >= cv or random.random() < 2.718281828 ** ((nv - cv) / T):
                    cv = nv
                    if ins:
                        where[i] = nr if tgt is None else tgt
                    else:
                        where.pop(i, None)
                    if src is not None and not src:
                        for q, r in enumerate(cur):
                            if r is src:
                                del cur[q]
                                break
                    refresh()
                    if cv > bv:
                        bv = cv
                        best = [r[:] for r in cur if r]
                    continue
                if ins:
                    if tgt is None:
                        for q, r in enumerate(cur):
                            if r is nr:
                                del cur[q]
                                break
                    else:
                        del tgt[qq]
            for r, old in changed:
                r[:] = old
    if len(best) > 1:
        for q in range(max(0, len(best) - 200), len(best)):
            alt = best[:q] + best[q + 1:] + [best[q]]
            v = total(alt) if n <= 3000 else -1
            if v > bv:
                bv = v
                best = alt
    out = []
    first = True
    for r in best:
        if not first:
            out.append('0 0')
        first = False
        out.append('%d %d %d' % (X[r[0]], Y[r[0]], len(r)))
        for i in r[1:]:
            out.append('%d %d' % (X[i], Y[i]))
    print('\n'.join(out))
main()
