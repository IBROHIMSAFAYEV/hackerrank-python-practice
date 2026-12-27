# HackerRank: Candles Counting

import sys
from array import array
def main():
    d = list(map(int, sys.stdin.read().split()))
    n, k = d[:2]
    M = 10**9 + 7
    S = 1 << k
    W = (1 << 64) - 1
    has = [sum(W << (64 * m) for m in range(S) if m >> c & 1) for c in range(k)]
    no = [sum(W << (64 * m) for m in range(S) if not m >> c & 1) for c in range(k)]
    hs = sorted(set(d[2:2 + 2 * n:2]))
    ix = {h: i for i, h in enumerate(hs)}
    N = len(hs)
    t = [0] * (N + 1)
    for e in range(n):
        h, c = ix[d[2 + 2 * e]], d[3 + 2 * e] - 1
        s, i = 1, h
        while i:
            s += t[i]
            i &= i - 1
        v = (s & has[c]) + ((s & no[c]) << (64 << c))
        l = array('Q', v.to_bytes(8 * S, sys.byteorder))
        v = int.from_bytes(array('Q', [x % M for x in l]).tobytes(), sys.byteorder)
        i = h + 1
        while i <= N:
            t[i] += v
            i += i & -i
    s, i = 0, N
    while i:
        s += t[i]
        i &= i - 1
    print((s >> (64 * (S - 1))) % M)
main()
