# HackerRank: Jaggu Playing with Balloons

import sys
from operator import mul
from bisect import bisect_right
def main():
    D = sys.stdin.buffer.read().split()
    N = 1000000
    TOP = 61 << 14
    def table(n):
        c = [0]*n
        F = [[0]*n for _ in range(n)]
        for s in range(1, n):
            x = s
            while x < n:
                c[s] += 1
                for y in range(x, n):
                    F[y][s] += 1
                x += x & -x
        return c, F
    c1, F1 = table(256)
    c2, F2 = table(64)
    def end(p):
        while p <= N:
            p += p & -p
        return p
    ends = {}
    for p in range(TOP+1, N+1):
        ends.setdefault(end(p), 62+len(ends))
    G = 62+len(ends)
    cells = []
    for g in range(1, G):
        c = {}
        if g < 62:
            x = g << 14; t = 1000
        else:
            x = [e for e in ends if ends[e] == g][0]-N; t = 999
        for _ in range(t):
            while x <= N:
                c[x] = c.get(x, 0)+1
                x += x & -x
            x -= N
        cells.append(c)
    U = sorted(set().union(*cells))
    F3 = [[0]*G]
    row = [0]*G
    for u in U:
        for g in range(1, G):
            row[g] += cells[g-1].get(u, 0)
        F3.append(row[:])
    T = [[0]*256 for _ in range(3907)]
    M = [[0]*64 for _ in range(63)]
    S1 = [[0]*64 for _ in range(63)]
    S2 = [0]*63
    W = [0]*G
    Z = [0]*(N-TOP+1)
    def prefix(x):
        s = sum(map(mul, W, F3[bisect_right(U, x)]))
        if x >= TOP:
            return s+sum(Z[:x-TOP+1])+sum(S2)
        g = x >> 14; h = x >> 8 & 63
        return s+sum(S2[:g])+sum(map(mul, M[g], F2[h]))+sum(S1[g][:h])+sum(map(mul, T[x >> 8], F1[x & 255]))
    out = []
    p = 1
    for _ in range(int(D[0])):
        if D[p] == b'U':
            x = int(D[p+1]); m = int(D[p+2]); d = int(D[p+3]); p += 4
            for _ in range(50):
                if x <= TOP:
                    h = x >> 8
                    y = x & 255
                    if y:
                        T[h][y] += m
                        z = m*c1[y]
                        g = h >> 6
                        S1[g][h & 63] += z
                        S2[g] += z
                        h += 1
                    g = h >> 6
                    y = h & 63
                    if y:
                        M[g][y] += m
                        S2[g] += m*c2[y]
                        g += 1
                    W[g] += m
                else:
                    y = x
                    while y <= N:
                        Z[y-TOP] += m
                        y += y & -y
                    W[ends[y]] += m
                x += d
                if x > N:
                    x -= N
        else:
            l = int(D[p+1]); r = int(D[p+2]); p += 3
            out.append(prefix(r)-prefix(l-1))
    print('\n'.join(map(str, out)))
main()
