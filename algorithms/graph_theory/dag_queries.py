# HackerRank: DAG Queries

import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, q = data[:3]
    out = [[] for _ in range(n)]
    inc = [[] for _ in range(n)]
    deg = [0] * n
    p = 3
    for i in range(p, p + 2 * m, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        out[u].append(v)
        inc[v].append(u)
        deg[v] += 1
    p += 2 * m
    order = [v for v in range(n) if deg[v] == 0]
    for u in order:
        for v in out[u]:
            deg[v] -= 1
            if deg[v] == 0:
                order.append(v)
    sets, caps, asks = [], [], []
    for t in range(q):
        k = data[p]
        if k == 3:
            asks.append((t, data[p + 1] - 1))
            p += 2
        else:
            (sets if k == 1 else caps).append((t, data[p + 1] - 1, data[p + 2]))
            p += 3
    B = 4000

    def spread(ops):
        # bit i of mask[v]: operation i reaches v
        mask = [0] * n
        for i, (_, v, _) in enumerate(ops):
            mask[v] |= 1 << i
        for v in order:
            x = mask[v]
            for u in inc[v]:
                x |= mask[u]
            mask[v] = x
        return mask

    # Pass 1: the last "set" that reached the vertex before each question
    reset = [(-1, 0)] * len(asks)
    for l in range(0, len(sets), B):
        ops = sets[l:l + B]
        times = [o[0] for o in ops]
        mask = spread(ops)
        for i, (t, v) in enumerate(asks):
            x = mask[v]
            if x and t > times[0]:
                x &= (1 << bisect_right(times, t)) - 1
                if x:
                    o = ops[x.bit_length() - 1]
                    reset[i] = (o[0], o[2])
    # Pass 2: caps in blocks of growing x; inside a block bits follow time,
    # so the period after the reset is a bit range.
    res = [r[1] for r in reset]
    caps.sort(key=lambda o: o[2])
    waiting = range(len(asks))
    for l in range(0, len(caps), B):
        by_x = caps[l:l + B]
        ops = sorted(by_x)
        times = [o[0] for o in ops]
        place = {t: i for i, t in enumerate(times)}
        prefix = [0]
        for o in by_x:
            prefix.append(prefix[-1] | 1 << place[o[0]])
        mask = spread(ops)
        rest = []
        for i in waiting:
            t, v = asks[i]
            x = mask[v]
            if x:
                x &= (1 << bisect_right(times, t)) - 1
                x >>= bisect_right(times, reset[i][0])
            if not x:
                rest.append(i)
                continue
            x <<= bisect_right(times, reset[i][0])
            lo, hi = 1, len(by_x)
            while lo < hi:
                mid = (lo + hi) // 2
                if x & prefix[mid]:
                    hi = mid
                else:
                    lo = mid + 1
            res[i] = min(res[i], by_x[lo - 1][2])
        waiting = rest
    print('\n'.join(map(str, res)))


main()
