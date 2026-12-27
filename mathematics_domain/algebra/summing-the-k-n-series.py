# HackerRank: Summing the K-N series
# https://www.hackerrank.com/challenges/summing-the-k-n-series/problem

M = 10**9 + 7
for _ in range(int(input())):
    n, k = map(int, input().split())
    m = k + 1  # interpolation points 0..m
    y = [0]
    for i in range(1, m + 1):
        y.append((y[-1] + pow(i, k, M)) % M)
    if n <= m:
        print(y[n])
        continue
    pre = [1] * (m + 2)
    for i in range(m + 1):
        pre[i + 1] = pre[i] * ((n - i) % M) % M
    suf = [1] * (m + 2)
    for i in range(m, -1, -1):
        suf[i] = suf[i + 1] * ((n - i) % M) % M
    fact = [1] * (m + 1)
    for i in range(1, m + 1):
        fact[i] = fact[i - 1] * i % M
    res = 0
    for i in range(m + 1):
        t = y[i] * pre[i] % M * suf[i + 1] % M * pow(fact[i] * fact[m - i], M - 2, M)
        res += -t if (m - i) % 2 else t
    print(res % M)
