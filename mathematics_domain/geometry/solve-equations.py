# HackerRank: Solve Equations
# https://www.hackerrank.com/challenges/solve-equations/problem

import sys
from math import gcd
def inv(a, m):
    if m == 1:
        return 0
    r0, r1, s0, s1 = a % m, m, 1, 0
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    return s0 % m
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(d[0]):
        a, b, c = d[1 + 3 * i:4 + 3 * i]
        g = gcd(a, b)
        a //= g; b //= g; c //= g
        x0 = c % b * inv(a, b) % b
        den = a * a + b * b
        k = (a * c - x0 * den) // (den * b)
        best = None
        for t in (k, k + 1, k + 2):
            x = x0 + t * b
            if x > 0:
                y = (c - a * x) // b
                v = (x * x + y * y, x, y)
                if best is None or v < best:
                    best = v
        out.append("%d %d" % (best[1], best[2]))
    print("\n".join(out))
main()
