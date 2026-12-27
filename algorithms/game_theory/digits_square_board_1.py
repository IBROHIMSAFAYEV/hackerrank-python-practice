# HackerRank: Digits Square Board

from operator import or_, xor

BIT = [1 << i for i in range(128)].__getitem__

def flip(a, cols):
    out = []
    for c in range(cols):
        out += a[c::cols]
    return out

for _ in range(int(input())):
    n = int(input())
    p = [[0] * (n + 1)]
    for _ in range(n):
        row = [0]
        for j, x in enumerate(input().split()):
            row.append(row[-1] + (x not in '2357') + p[-1][j + 1] - p[-1][j])
        p.append(row)
    # G[h][w]: grundy values of h x w boards by corner, row by row; T is the same column by column
    G = [[None] * (n + 1) for _ in range(n + 1)]
    T = [[None] * (n + 1) for _ in range(n + 1)]
    for h in range(1, n + 1):
        for w in range(1, n + 1):
            R, C = n - h + 1, n - w + 1
            N = R * C
            a = [0] * N
            for k in range(1, h):
                a = list(map(or_, a, map(BIT, map(xor, G[k][w], G[h - k][w][k * C:k * C + N]))))
            b = [0] * N
            for k in range(1, w):
                b = list(map(or_, b, map(BIT, map(xor, T[h][k], T[h][w - k][k * R:k * R + N]))))
            a = list(map(or_, a, flip(b, R)))
            i = 0
            for r in range(R):
                lo, hi = p[r], p[r + h]
                for c in range(C):
                    if hi[c + w] - lo[c + w] - hi[c] + lo[c]:
                        s = a[i]
                        a[i] = (~s & (s + 1)).bit_length() - 1
                    else:
                        a[i] = 0
                    i += 1
            G[h][w] = a
            T[h][w] = flip(a, C)
    print('First' if G[n][n][0] else 'Second')
