# HackerRank: Drive

import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, k = data[:3]
    d = [0] + data[3:2 + n] + [0]
    pos = 2 + n
    last = [0] * (n + 1)
    off = [0] * (n + 1)
    total = 0
    for i in range(pos, pos + 3 * m, 3):
        t, s, e = data[i], data[i + 1], data[i + 2]
        if t > last[s]:
            last[s] = t
        off[e] += 1
        total -= t
    # slack[i]: time the bus can win before it has to wait at station i
    slack = [0] * (n + 1)
    pre = [0] * (n + 1)
    now = 0
    for i in range(1, n + 1):
        pre[i] = pre[i - 1] + off[i]
        total += now * off[i]
        slack[i] = now - last[i]
        now = max(now, last[i]) + d[i]
    # sparse table over (slack, station)
    big = n + 1
    table = [[slack[i] * big + i for i in range(n + 1)]]
    j = 1
    while 2 * j <= n:
        row = table[-1]
        table.append(list(map(min, row, row[j:])))
        j *= 2

    def lowest(a, b):
        z = (b - a + 1).bit_length() - 1
        row = table[z]
        return divmod(min(row[a], row[b - (1 << z) + 1]), big)

    nxt = list(range(n + 2))  # skips roads already reduced to zero

    def road(i):
        while i < n:
            if nxt[i] != i:
                nxt[i] = nxt[nxt[i]]
                i = nxt[i]
            elif d[i] == 0:
                nxt[i] = i + 1
                i += 1
            else:
                break
        return i

    # Block (l, r): stations where the bus waits.  Its first usable road e
    # helps everybody leaving at e+1..r; all stations between e and r
    # have lost the same amount "used" of their slack so far.
    heap = []

    def put(l, r, used):
        e = road(l)
        if e < r and pre[r] > pre[e]:
            heappush(heap, (pre[e] - pre[r], e, r, used))

    start = 1
    for i in range(2, n + 1):
        if i == n or slack[i] <= 0:
            put(start, i, 0)
            start = i
    while k and heap:
        gain, e, r, used = heappop(heap)
        x = min(k, d[e])
        if e + 1 < r:
            low, z = lowest(e + 1, r - 1)
            low -= used
            if low == 0:
                put(e, z, used)
                put(z, r, used)
                continue
            x = min(x, low)
        k -= x
        d[e] -= x
        total += x * gain
        put(e, r, used + x)
    print(total)


main()
