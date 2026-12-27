# HackerRank: Cycle Representation
# https://www.hackerrank.com/challenges/cycle-representation/problem

import sys
def main():
    M = 10 ** 9 + 7
    data = list(map(int, sys.stdin.read().split()))
    f = [1] * 1100
    for i in range(1, 1100):
        f[i] = f[i - 1] * i % M
    g = [pow(x, M - 2, M) for x in f]
    def C(n, k):
        if k < 0 or k > n:
            return 0
        return f[n] * g[k] % M * g[n - k] % M
    pos = 1
    for _ in range(data[0]):
        n, m = data[pos], data[pos + 1]
        cnt = {}
        for l in data[pos + 2:pos + 2 + m]:
            cnt[l] = cnt.get(l, 0) + 1
        pos += 2 + m
        coef = pow(n, M - 2, M)
        for l, c in cnt.items():
            coef = coef * pow(f[n] * g[n - l] % M * pow(l, M - 2, M) % M, c, M) % M
        tot = 0
        for k in range(n):
            v = pow(pow(C(n - 1, k), M - 2, M), m - 1, M)
            for l, c in cnt.items():
                if l == n:
                    ch = (-1) ** k
                else:
                    ch = C(n - l - 1, k) - (-1) ** l * C(n - l - 1, k - l)
                v = v * pow(ch % M, c, M) % M
                if not v:
                    break
            tot += -v if k % 2 else v
        print(tot * coef % M)
main()
