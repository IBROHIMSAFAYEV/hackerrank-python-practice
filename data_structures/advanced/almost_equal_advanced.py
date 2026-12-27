# HackerRank: Almost Equal - Advanced

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_left, bisect_right
from itertools import accumulate
from operator import itemgetter, sub
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, K = data[0], data[1]
    h = data[2:2 + n]
    q = data[2 + n]
    L = data[3 + n:3 + n + 2 * q:2]
    R = [r + 1 for r in data[4 + n:4 + n + 2 * q:2]]
    if n == 1:
        OUT(chr(10).join(['0'] * q))
        return
    order = sorted(range(n), key=h.__getitem__)
    s = [h[i] for i in order]
    rank = [0] * n
    for k, i in enumerate(order):
        rank[i] = k
    low = itemgetter(*[bisect_left(s, v - K) for v in h])
    high = itemgetter(*[bisect_right(s, v + K) for v in h])
    # G(x, y) = matching ordered pairs with i < x, j < y; answer = (G(R,R) - 2 G(R,L) + G(L,L) - len) / 2
    B = 400
    half = B // 2
    m = n // B + 2
    by_l = [[] for _ in range(m)]
    by_r = [[] for _ in range(m)]
    for t in range(q):
        by_l[(L[t] + half) // B].append(t)
        by_r[(R[t] + half) // B].append(t)
    cross = [0] * q
    present = [0] * n
    diag = [0] * (n + 1)
    done = 0
    for b in range(m):
        e = min(n, b * B)
        for i in range(done, e):
            present[rank[i]] = 1
        done = e
        if e:
            D = list(accumulate(present, initial=0))
            row = list(accumulate(map(sub, high(D), low(D)), initial=0))
        else:
            row = [0] * (n + 1)
        for t in by_l[b]:
            c = (R[t] + half) // B * B
            cross[t] += row[R[t]] - row[c if c < n else n]
        for t in by_r[b]:
            cross[t] += row[L[t]]
    # G(x, x) by a Fenwick sweep
    tree = [0] * (n + 1)
    lo = low(range(n + 1))
    hi = high(range(n + 1))
    g = 0
    for x in range(n):
        c = 0
        i = hi[x]
        j = lo[x]
        while i > j:
            c += tree[i]
            i &= i - 1
        while j > i:
            c -= tree[j]
            j &= j - 1
        g += 2 * c + 1
        diag[x + 1] = g
        i = rank[x] + 1
        while i <= n:
            tree[i] += 1
            i += i & -i
    out = []
    for t in range(q):
        l, r = L[t], R[t]
        yb = min(n, (l + half) // B * B)
        xb = min(n, (r + half) // B * B)
        g = cross[t]
        if yb != l and xb != r:
            if yb < l:
                u, sign = h[yb:l], 1
            else:
                u, sign = h[l:yb], -1
            if xb < r:
                v = h[xb:r]
            else:
                v, sign = h[r:xb], -sign
            if len(u) > len(v):
                u, v = v, u
            v.sort()
            c = 0
            for w in u:
                c += bisect_right(v, w + K) - bisect_left(v, w - K)
            g += sign * c
        out.append((diag[r] - 2 * g + diag[l] - (r - l)) // 2)
    OUT(chr(10).join(map(str, out)))
main()
