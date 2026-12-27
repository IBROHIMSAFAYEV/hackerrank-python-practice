# HackerRank: Airports

import sys
from bisect import bisect_left, insort
from heapq import heappush, heappop


def solve(n, d, xs):
    # Cost = 2d - (max - min) - (largest gap free of inner points inside
    # the window [max - d, min + d]).
    res = [0] * n
    S = 18
    MASK = (1 << S) - 1
    off = 1 << 30
    xs = [x + off for x in xs]
    blocks = [[xs[0] << S]]
    tops = [blocks[0][-1]]
    nxt = [-1] * n
    prv = [-1] * n
    heap = []
    lo = hi = 0          # ids of the minimum and the maximum
    LIMIT = 1200
    for i in range(1, n):
        x = xs[i]
        key = x << S | i
        # successor
        b = bisect_left(tops, key)
        if b == len(tops):
            p, s = hi, -1
        else:
            block = blocks[b]
            s = block[bisect_left(block, key)] & MASK
            p = prv[s]
        prv[i], nxt[i] = p, s
        if p >= 0:
            nxt[p] = i
        if s >= 0:
            prv[s] = i
        if b == len(tops):
            b -= 1
            blocks[b].append(key)
            tops[b] = key
        else:
            insort(blocks[b], key)
        if len(blocks[b]) > LIMIT:
            half = LIMIT // 2
            right = blocks[b][half:]
            del blocks[b][half:]
            blocks.insert(b + 1, right)
            tops[b] = blocks[b][-1]
            tops.insert(b + 1, right[-1])
        if p < 0:
            old, lo = lo, i
            q = nxt[old]
            if q >= 0 and q != hi:
                heappush(heap, (xs[old] - xs[q], old, q))
        elif s < 0:
            old, hi = hi, i
            q = prv[old]
            if q >= 0 and q != lo:
                heappush(heap, (xs[q] - xs[old], q, old))
        else:
            if p != lo:
                heappush(heap, (xs[p] - x, p, i))
            if s != hi:
                heappush(heap, (x - xs[s], i, s))
        spread = xs[hi] - xs[lo]
        need = 2 * d - spread
        if need <= 0:
            break
        if i == 1:
            res[i] = max(0, d - spread)
            continue
        wl = xs[hi] - d
        wr = xs[lo] + d
        # first inner point >= wl, last inner point <= wr
        if wl <= xs[lo]:
            f = nxt[lo]
            l = prv[hi]
        else:
            k = wl << S
            b = bisect_left(tops, k)
            block = blocks[b]
            f = block[bisect_left(block, k)] & MASK
            if f == lo:
                f = nxt[f]
            k = (wr + 1) << S
            b = bisect_left(tops, k)
            if b == len(tops):
                l = prv[hi]
            else:
                block = blocks[b]
                l = prv[block[bisect_left(block, k)] & MASK]
                if l == hi:
                    l = prv[l]
        if f == hi or l == lo or f < 0 or l < 0 or xs[f] > wr or xs[l] < wl:
            gap = min(need, d)
        else:
            gap = max(xs[f] - wl, wr - xs[l])
            while heap:
                g, a, c = heap[0]
                if nxt[a] == c and xs[a] >= wl and xs[c] <= wr:
                    if -g > gap:
                        gap = -g
                    break
                heappop(heap)
        res[i] = need - gap
    return res


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        n, d = data[p], data[p + 1]
        p += 2
        out.append(' '.join(map(str, solve(n, d, data[p:p + n]))))
        p += n
    print('\n'.join(out))


main()
