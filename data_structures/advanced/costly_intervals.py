# HackerRank: Costly Intervals

import sys
from bisect import bisect_left

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    a = data[2:2 + n]
    best = [0] * n
    big = []
    small = []
    groups = []
    for r, x in enumerate(a):
        while big and a[big[-1]] <= x:
            big.pop()
        big.append(r)
        while small and a[small[-1]] >= x:
            small.pop()
        small.append(r)
        # groups of starts sharing the same OR and AND, leftmost first: (first start, or, and)
        fresh = []
        po = pa = -1
        for s, o, d in groups:
            o |= x
            d &= x
            if o != po or d != pa:
                fresh.append((s, o, d))
                po, pa = o, d
        if po != x or pa != x:
            fresh.append((r, x, x))
        groups = fresh
        m = len(groups)
        for g in range(m):
            s, o, d = groups[g]
            room = o - d - k
            if room < 0:
                break
            e = groups[g + 1][0] - 1 if g + 1 < m else r
            if a[big[bisect_left(big, e)]] - a[small[bisect_left(small, e)]] <= room:
                while s < e:
                    mid = (s + e) // 2
                    if a[big[bisect_left(big, mid)]] - a[small[bisect_left(small, mid)]] <= room:
                        e = mid
                    else:
                        s = mid + 1
                best[r] = r - s + 1
                break
    out = [-1] * n
    skip = list(range(n + 1))
    for r in sorted(range(n), key=best.__getitem__, reverse=True):
        length = best[r]
        if not length:
            break
        i = r - length + 1
        while True:
            while skip[i] != i:
                skip[i] = skip[skip[i]]
                i = skip[i]
            if i > r:
                break
            out[i] = length
            skip[i] = i + 1
    print(*out, sep=chr(10))

main()
