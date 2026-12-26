# HackerRank: Best spot

import sys
from decimal import Decimal, getcontext, MAX_EMAX

def main():
    data = list(map(int, sys.stdin.read().split()))
    R, C = data[0], data[1]
    land = data[2:2 + R * C]
    pos = 2 + R * C
    H, W = data[pos], data[pos + 1]
    pat = data[pos + 2:pos + 2 + H * W]
    a = [v + 20 for v in land]
    b = [v + 20 for v in pat]
    L = (H - 1) * C + W
    flat = [0] * L
    for h in range(H):
        flat[h * C:h * C + W] = b[h * W:h * W + W]
    getcontext().prec = 9 * (len(a) + L) + 50
    getcontext().Emax = MAX_EMAX
    x = Decimal(''.join(['%09d' % v for v in reversed(a)]))
    y = Decimal(''.join(['%09d' % v for v in flat]))
    n = len(a) + L
    e = 9 * n
    s = format(x * y, 'f').zfill(e)
    sb = sum(v * v for v in b)
    S = [[0] * (C + 1)]
    for r in range(R):
        row = [0]
        t = 0
        p = S[-1]
        for c in range(C):
            v = a[r * C + c]
            t += v * v
            row.append(p[c + 1] + t)
        S.append(row)
    best = None
    for r in range(R - H + 1):
        A = S[r]
        B = S[r + H]
        for c in range(C - W + 1):
            t = r * C + c + L - 1
            cor = int(s[e - 9 * (t + 1):e - 9 * t])
            v = B[c + W] - B[c] - A[c + W] + A[c] - 2 * cor
            if best is None or v < best:
                best = v
                br, bc = r, c
    print(best + sb)
    print(br + 1, bc + 1)

main()
