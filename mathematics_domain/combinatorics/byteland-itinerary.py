# HackerRank: Byteland Itinerary
# https://www.hackerrank.com/challenges/byteland-itinerary/problem

import sys
def main():
    M = 10 ** 9 + 7
    n, m, k = map(int, sys.stdin.readline().split())
    N = n - 1
    f = [1] * (n + 1)
    for i in range(1, n + 1):
        f[i] = f[i - 1] * i % M
    g = [1] * (n + 1)
    g[n] = pow(f[n], M - 2, M)
    for i in range(n, 0, -1):
        g[i - 1] = g[i] * i % M
    p = 2 * k * pow(m * m, M - 2, M) % M
    q = (1 - p) % M
    def b(A, L, w):
        s = 0
        c = 1
        for j in range(A // (L + 1) + 1):
            a = A - j * L
            s += c * f[a] % M * g[j] % M * g[a - j] % M
            c = c * w % M
        return s % M
    ans = 1
    pl = 1
    for L in range(1, N + 1):
        pl = pl * p % M
        w = -q * pl % M
        Q = b(N, L, w) - pl * b(N - L, L, w)
        ans += 1 - Q
    print(ans % M)
main()
