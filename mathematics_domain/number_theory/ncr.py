# HackerRank: nCr
# https://www.hackerrank.com/challenges/ncr/problem

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 142857
    tabs = []
    for p in (11, 13, 37):
        C = [[0] * p for _ in range(p)]
        for i in range(p):
            C[i][0] = 1
            for j in range(1, i + 1):
                C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % p
        k = MOD // p
        tabs.append((p, C, k * pow(k, p - 2, p) % MOD))
    F = [1]
    for i in range(1, 27):
        F.append(F[-1] * (i if i % 3 else 1) % 27)
    I = [pow(x, 17, 27) for x in F]
    k = MOD // 27
    c27 = k * pow(k, 17, 27) % MOD
    def fac(x, t):
        # 3-free part of x! (or its inverse) mod 27, and the exponent of 3
        u = 1
        v = 0
        while x:
            u = u * t[x % 27] % 27
            if x // 27 & 1:
                u = -u
            x //= 3
            v += x
        return u, v
    o = []
    for t in range(D[0]):
        n = D[1 + 2 * t]
        r = D[2 + 2 * t]
        a, x = fac(n, F)
        b, y = fac(r, I)
        c, z = fac(n - r, I)
        s = a * b * c * 3 ** min(x - y - z, 3) % 27 * c27
        for p, C, w in tabs:
            f = 1
            i = n
            j = r
            while j and f:
                f = f * C[i % p][j % p] % p
                i //= p
                j //= p
            s += f * w
        o.append(s % MOD)
    print("\n".join(map(str, o)))
main()
