# HackerRank: Oil Well

import sys, os
from operator import add
def edge(g, r, c):
    # res[w][h][x][y] = cost of drilling cells y..y+w-1 of row x when it closes a box of height h (width w)
    P = []
    for row in g:
        p = [0]
        for v in row:
            p.append(p[-1] + v)
        P.append(p)
    res = {}
    for w in range(1, c + 1):
        ker = [max(t, w - 1 - t) for t in range(w)]
        m = c - w + 1
        cur = [[sum([ker[t] for t in range(w) if row[y + t]]) for y in range(m)] for row in g]
        L = [None, cur]
        for h in range(2, r + 1):
            # cells whose horizontal reach is at most h-2 pay one more
            a = max(0, w - h + 1)
            b = min(w - 1, h - 2)
            if a <= b:
                cur = [[v + q - s for v, q, s in zip(o, p[b + 1:], p[a:])] for o, p in zip(cur, P)]
            L.append(cur)
        res[w] = L
    return res
def main():
    d = list(map(int, sys.stdin.read().split()))
    r, c = d[0], d[1]
    g = [d[2 + i * c:2 + (i + 1) * c] for i in range(r)]
    RC = edge(g, r, c)
    CC = edge([list(t) for t in zip(*g)], c, r)   # CC[h][w][col][x]
    for h in range(1, r + 1):
        cur = {}
        for w in range(1, c + 1):
            m = c - w + 1
            if h == 1 and w == 1:
                cur[1] = [[0] * c for _ in range(r)]
                continue
            best = None
            if h > 1:
                e = RC[w][h]
                q = prev[w]
                best = [list(map(min, map(add, q[x], e[x + h - 1]), map(add, q[x + 1], e[x]))) for x in range(r - h + 1)]
            if w > 1:
                e = CC[h][w]
                q = cur[w - 1]
                nb = []
                for x in range(r - h + 1):
                    ex = [col[x] for col in e]
                    nb.append(list(map(min, map(add, q[x], ex[w - 1:]), map(add, q[x][1:], ex))))
                best = nb if best is None else [list(map(min, a, b)) for a, b in zip(best, nb)]
            cur[w] = best
        prev = cur
    return prev[c][0][0]
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
