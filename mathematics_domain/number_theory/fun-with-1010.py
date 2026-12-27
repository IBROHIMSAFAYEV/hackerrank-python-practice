# HackerRank: Fun with 1010
# https://www.hackerrank.com/challenges/fun-with-1010/problem

import sys
def main():
    M = 2000003
    f = [1] * M
    for i in range(1, M):
        f[i] = f[i - 1] * i % M
    g = [1] * M
    g[M - 1] = pow(f[M - 1], M - 2, M)
    for i in range(M - 1, 0, -1):
        g[i - 1] = g[i] * i % M
    def C(n, k):
        r = 1
        while k:
            a = n % M
            b = k % M
            if b > a:
                return 0
            r = r * f[a] % M * g[b] % M * g[a - b] % M
            n //= M
            k //= M
        return r
    d = list(map(int, sys.stdin.read().split()))
    h = (M + 1) // 2
    out = []
    for i in range(d[0]):
        n = d[1 + 2 * i] - 1
        m = d[2 + 2 * i]
        p = pow(2, n % (M - 1), M)
        c = C(2 * n, n)
        a = n % M
        c3 = p * p % M * p % M * (a * h + 1) - 3 * a * p % M * h % M * h % M * c
        c2 = (a + 2) * p % M * p % M * h - a * h % M * c
        c1 = (a + 2) * p % M * h
        out.append((c3 - 3 * c2 + 3 * c1 - (a + 1) + (m - n) % M * pow(p - 1, 3, M)) % M)
    print("\n".join(map(str, out)))
main()
