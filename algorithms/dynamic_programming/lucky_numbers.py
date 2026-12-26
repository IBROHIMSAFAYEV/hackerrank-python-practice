# HackerRank: Lucky Numbers

import sys
from array import array

def main():
    data = sys.stdin.read().split()
    K = 18
    S = 9 * K + 10
    Q = 81 * K + 82
    pr = [False, False] + [True] * Q
    for i in range(2, Q):
        if pr[i]:
            for j in range(i * i, Q + 1, i):
                pr[j] = False
    base = sum([1 << (64 * q) for q in range(Q) if pr[q]])
    cur = [base if pr[s] else 0 for s in range(S)]
    L = []
    for k in range(K + 1):
        L.append([array('Q', x.to_bytes(8 * Q, 'little')) for x in cur])
        nxt = []
        for s in range(S):
            t = 0
            for d in range(10):
                if s + d < S:
                    t += cur[s + d] >> (64 * d * d)
            nxt.append(t)
        cur = nxt

    memo = {}
    def f(n):
        if n in memo:
            return memo[n]
        ds = str(n)
        k = len(ds)
        r = s = q = 0
        for c in ds:
            k -= 1
            T = L[k]
            c = int(c)
            for d in range(c):
                r += T[s + d][q + d * d]
            s += c
            q += c * c
        memo[n] = r
        return r

    out = []
    for i in range(int(data[0])):
        out.append(f(int(data[2 * i + 2]) + 1) - f(int(data[2 * i + 1])))
    print('\n'.join(map(str, out)))

main()
