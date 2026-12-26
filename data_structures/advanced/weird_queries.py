# HackerRank: Two Array Problem

import sys
from array import array
from math import sqrt

def circle(s, p):
    # smallest circle through p that covers the points of s (at most 3 of them)
    px, py = p
    best = None
    k = len(s)
    for i in range(k):
        ax, ay = s[i]
        cx = (ax + px) / 2
        cy = (ay + py) / 2
        r = (cx - px) ** 2 + (cy - py) ** 2
        lim = r * (1 + 1e-11) + 1e-9
        for x, y in s:
            if (x - cx) ** 2 + (y - cy) ** 2 > lim:
                break
        else:
            if best is None or r < best[2]:
                best = (cx, cy, r, [s[i], p])
    if best:
        return best
    for i in range(k):
        ax = s[i][0] - px
        ay = s[i][1] - py
        a2 = ax * ax + ay * ay
        for j in range(i):
            bx = s[j][0] - px
            by = s[j][1] - py
            d = 2 * (ax * by - ay * bx)
            if d == 0:
                continue
            b2 = bx * bx + by * by
            ux = (by * a2 - ay * b2) / d
            uy = (ax * b2 - bx * a2) / d
            r = ux * ux + uy * uy
            if best is not None and r >= best[2]:
                continue
            cx = px + ux
            cy = py + uy
            lim = r * (1 + 1e-11) + 1e-9
            for x, y in s:
                if (x - cx) ** 2 + (y - cy) ** 2 > lim:
                    break
            else:
                best = (cx, cy, r, [s[i], s[j], p])
    return best

def radius(xs, ys):
    cx = xs[0]
    cy = ys[0]
    r = 0.0
    s = [(cx, cy)]
    while True:
        d = [(x - cx) ** 2 + (y - cy) ** 2 for x, y in zip(xs, ys)]
        far = max(d)
        if far <= r * (1 + 1e-11) + 1e-9:
            return sqrt(r)
        i = d.index(far)
        c = circle(s, (xs[i], ys[i]))
        if c is None or c[2] <= r:
            return sqrt(far)
        cx, cy, r, s = c

def main():
    data = array('i', map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    # every array is kept together with its mirror image, so a reversal is just a copy
    a = [data[2:2 + n], data[2 + n:2 + 2 * n]]
    fw = [memoryview(a[0]), memoryview(a[1])]
    b = [a[0][::-1], a[1][::-1]]
    bw = [memoryview(b[0]), memoryview(b[1])]
    tmp = memoryview(array('i', [0]) * n)
    p = 2 + 2 * n
    out = []
    for _ in range(m):
        t = data[p]
        if t == 1:
            i, l, r = data[p + 1:p + 4]
            p += 4
            l -= 1
            f = fw[i]
            g = bw[i]
            k = r - l
            tmp[:k] = f[l:r]
            f[l:r] = g[n - r:n - l]
            g[n - r:n - l] = tmp[:k]
        elif t == 2:
            i, l1, r1, l2, r2 = data[p + 1:p + 6]
            p += 6
            l1 -= 1
            l2 -= 1
            for f, x1, y1, x2, y2 in ((fw[i], l1, r1, l2, r2), (bw[i], n - r2, n - l2, n - r1, n - l1)):
                tmp[:y2 - x1] = f[x1:y2]
                k1 = y1 - x1
                k2 = y2 - x2
                f[x1:x1 + k2] = tmp[x2 - x1:y2 - x1]
                f[x1 + k2:y2 - k1] = tmp[k1:x2 - x1]
                f[y2 - k1:y2] = tmp[:k1]
        else:
            l = data[p + 1] - 1
            r = data[p + 2]
            p += 3
            if t == 3:
                k = r - l
                for (f, g), x, y in ((fw, l, r), (bw, n - r, n - l)):
                    tmp[:k] = f[x:y]
                    f[x:y] = g[x:y]
                    g[x:y] = tmp[:k]
            else:
                out.append("%.2f" % radius(a[0][l:r].tolist(), a[1][l:r].tolist()))
    print("\n".join(out))

main()
