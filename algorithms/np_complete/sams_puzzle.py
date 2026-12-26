# HackerRank: Sam's Puzzle (Approximate)

import sys
import time
import random

def main():
    t0 = time.time()
    LIM = 5.5
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    a0 = [data[1 + i * n:1 + i * n + n] for i in range(n)]
    GM = n * n * (n - 1)
    diag = [0.0] * (n * n + 1)
    v = 1
    for d in range(2 * n - 1):
        c = d + 1 if d < n else 2 * n - 1 - d
        for q in range(c):
            diag[v] = d + (q + 0.5) / c - 0.5 - (n - 1)
            v += 1

    def rot(a, i, j, k):
        sub = [a[r][j:j + k] for r in range(i, i + k)]
        for r, t in enumerate(zip(*sub[::-1])):
            a[i + r][j:j + k] = t

    def unrot(a, i, j, k):
        sub = [a[r][j:j + k] for r in range(i, i + k)]
        for r, t in enumerate(list(zip(*sub))[::-1]):
            a[i + r][j:j + k] = t

    def line(x):
        s = 0
        for i in range(n - 1):
            y = x[i]
            for z in x[i + 1:]:
                if z > y:
                    s += 1
        return s

    def good(a):
        return sum(map(line, a)) + sum(line(c) for c in zip(*a))

    def moves(a, W):
        S = [[0.0] * (n + 1)]
        R = [[0.0] * (n + 1)]
        for r in range(n):
            s = 0.0
            p = S[-1]
            q = R[-1]
            x = [0.0]
            y = [0.0]
            j = 1
            for v in a[r]:
                s += diag[v]
                x.append(p[j] + s)
                y.append(q[j] + s * r)
                j += 1
            S.append(x)
            R.append(y)
        res = []
        for k in range(2, n + 1):
            for i in range(n - k + 1):
                w = k - 1 + 2 * i
                E = [w * (y - x) - 2 * (z - u) for x, y, u, z in zip(S[i], S[i + k], R[i], R[i + k])]
                F = [y - x for x, y in zip(E, E[k:])]
                m = max(F)
                if m > 1e-9:
                    if W == 1:
                        if not res or m > res[0][0]:
                            res = [(m, i, F.index(m), k)]
                    else:
                        for j, f in enumerate(F):
                            if f > 1e-9:
                                res.append((f, i, j, k))
        if W > 1:
            res.sort(reverse=True)
            del res[W:]
        return res

    def beam(W, limit):
        cur = [(0.0, [r[:] for r in a0], None)]
        best = cur[0]
        for step in range(500):
            cand = []
            for q, (s, a, h) in enumerate(cur):
                for f, i, j, k in moves(a, W):
                    cand.append((s + f, q, i, j, k))
            if not cand:
                break
            cand.sort(reverse=True)
            seen = set()
            nxt = []
            for s, q, i, j, k in cand:
                key = round(s, 6)
                if key in seen:
                    continue
                seen.add(key)
                b = [r[:] for r in cur[q][1]]
                rot(b, i, j, k)
                nxt.append((s, b, ((i, j, k), cur[q][2])))
                if len(nxt) == W:
                    break
            cur = nxt
            if cur[0][0] > best[0]:
                best = cur[0]
            if time.time() - t0 > limit:
                break
        h = best[2]
        mv = []
        while h:
            mv.append(h[0])
            h = h[1]
        return best[1], mv[::-1]

    a, mv = beam(1, LIM)
    G = good(a)
    el = time.time() - t0
    W = min(25, int((LIM * 0.5) / max(el, 0.004) / 1.3))
    if W >= 2:
        b, mv2 = beam(W, LIM * 0.65)
        g = good(b)
        if g > G:
            a, mv, G = b, mv2, g
    while G < GM and len(mv) < 500 and time.time() - t0 < LIM:
        L = random.choice((1, 1, 2, 2, 3))
        L = min(L, 500 - len(mv))
        k = random.randint(2, min(n, 5))
        i = random.randint(0, n - k)
        j = random.randint(0, n - k)
        seq = [(i, j, k)]
        i1, j1, i2, j2 = i, j, i + k, j + k
        for _ in range(L - 1):
            k = random.randint(2, min(n, 5))
            i = min(max(i + random.randint(-1, 1), 0), n - k)
            j = min(max(j + random.randint(-1, 1), 0), n - k)
            seq.append((i, j, k))
            i1 = min(i1, i)
            j1 = min(j1, j)
            i2 = max(i2, i + k)
            j2 = max(j2, j + k)
        old = sum(map(line, a[i1:i2])) + sum(line([r[c] for r in a]) for c in range(j1, j2))
        for s in seq:
            rot(a, *s)
        new = sum(map(line, a[i1:i2])) + sum(line([r[c] for r in a]) for c in range(j1, j2))
        need = 0.5 * L * (GM - G) / (500 - len(mv))
        if new - old >= max(1, need):
            G += new - old
            mv += seq
        else:
            for s in reversed(seq):
                unrot(a, *s)
    print(len(mv))
    for i, j, k in mv:
        print(i + 1, j + 1, k)

main()
