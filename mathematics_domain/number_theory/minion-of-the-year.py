# HackerRank: Minion of the Year
# https://www.hackerrank.com/challenges/minion-of-the-year/problem

import sys
from math import gcd
def inverse(a, m):
    r0, r1, s0, s1 = m, a % m, 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    return s0 % m
def main():
    data = list(map(int, sys.stdin.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        P, Q = data[pos], data[pos + 1]
        pos += 2
        n = P - 1
        fs = []
        t = n
        p = 2
        while p * p <= t:
            if t % p == 0:
                fs.append(p)
                while t % p == 0:
                    t //= p
            p += 1
        if t > 1:
            fs.append(t)
        G = 1
        while any(pow(G, n // f, P) == 1 for f in fs):
            G += 1
        B = min(n, max(1, min(1000000, int((2.0 * Q * n) ** 0.5) + 1)))
        tab = {}
        x = 1
        for i in range(B):
            tab[x] = i
            x = x * G % P
        giant = pow(x, P - 2, P) if P > 2 else 1
        memo = {}
        def log(v):
            if v in memo:
                return memo[v]
            w = v
            k = 0
            while w not in tab:
                w = w * giant % P
                k += B
            memo[v] = (k + tab[w]) % n
            return memo[v]
        for _ in range(Q):
            A, BB, C, D = data[pos:pos + 4]
            pos += 4
            C %= P
            D %= P
            if C == 0 and D == 0:
                out.append(str(A + BB))
                continue
            if C == 0 or D == 0:
                out.append("wala")
                continue
            a = log(C)
            b = log(D)
            ga = gcd(a, n)
            gb = gcd(b, n)
            x0 = gb // gcd(gb, a)
            y0 = ga // gcd(ga, b)
            L = ga // gcd(ga, gb) * gb
            g = n // L
            al = A * x0
            be = BB * y0
            if g == 1:
                out.append(str(al + be))
                continue
            t = (a * x0 // L) * inverse(b * y0 // L, g) % g
            q, r = 1, t
            qw, s = 0, g
            best = al * q + be * r
            while r > 1:
                k = (s - 1) // r
                s -= k * r
                qw += k * q
                k = (r - 1) // s
                r -= k * s
                q += k * qw
                c = al * q + be * r
                if c < best:
                    best = c
            out.append(str(best))
    print("\n".join(out))
main()
