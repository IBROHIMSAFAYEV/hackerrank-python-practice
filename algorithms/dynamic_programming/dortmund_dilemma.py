# HackerRank: Dortmund Dilemma

import sys, os
from math import comb
def main():
    M = 10 ** 9 + 9
    d = list(map(int, sys.stdin.buffer.read().split()))
    T = d[0]
    ns = d[1:2 * T + 1:2]
    ks = d[2:2 * T + 1:2]
    N = max(ns)
    B = [None]  # B[q][n]: words of length n over q letters that have a border
    for q in range(1, max(ks) + 1):
        u = [0] * (N + 1)
        b = [0] * (N + 1)
        u[1] = x = q
        pw = q
        for n in range(2, N + 1):
            x = (q * x - u[n >> 1]) % M if not n & 1 else q * x % M
            u[n] = x
            pw = pw * q % M
            b[n] = pw - x
        B.append(b)
    co = [None] + [[(B[j], (-1) ** (k - j) * comb(k, j) * comb(26, k) % M) for j in range(1, k + 1)] for k in range(1, max(ks) + 1)]
    out = []
    for n, k in zip(ns, ks):
        s = 0
        for b, c in co[k]:
            s += b[n] * c
        out.append(s % M)
    return '\n'.join(map(str, out))
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
