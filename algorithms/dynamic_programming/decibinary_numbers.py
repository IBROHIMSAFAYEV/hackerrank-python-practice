# HackerRank: Decibinary Numbers

import sys
from bisect import bisect_left
from itertools import accumulate

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = 286000
    # d[i][v]: decibinary numbers of at most i digits with value v
    d = [[1]]
    for i in range(20):
        s = 1 << i
        size = min(N, 9 * (2 * s - 1) + 1)
        prev = d[-1]
        prev = prev + [0] * (size - len(prev))
        cur = prev[:s]
        t = 10 * s
        for v in range(s, min(t, size)):
            cur.append(cur[v - s] + prev[v])
        for v in range(t, size):
            cur.append(cur[v - s] + prev[v] - prev[v - t])
        d.append(cur)
    p = list(accumulate(d[20]))
    out = []
    for x in data[1:data[0] + 1]:
        v = bisect_left(p, x)
        if v:
            x -= p[v - 1]
        i = v.bit_length()
        r = 0
        while i > 0:
            i -= 1
            row = d[i]
            m = len(row)
            s = 1 << i
            c = 0
            while True:
                w = row[v] if v < m else 0
                if x <= w:
                    break
                x -= w
                v -= s
                c += 1
            r = r * 10 + c
        out.append(r)
    print(*out, sep=chr(10))

main()
