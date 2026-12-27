# HackerRank: GCD Sequence
# https://www.hackerrank.com/challenges/gcd-sequence/problem

M = 10 ** 9 + 7
L = 200001
f = [1] * (L + 1)
for i in range(1, L + 1):
    f[i] = f[i - 1] * i % M
g = [1] * (L + 1)
g[L] = pow(f[L], M - 2, M)
for i in range(L, 0, -1):
    g[i - 1] = g[i] * i % M
R = 100001
mu = [0] * (R + 1)
mu[1] = 1
for i in range(1, R + 1):
    if mu[i]:
        for j in range(2 * i, R + 1, i):
            mu[j] -= mu[i]
for _ in range(int(input())):
    n, k = map(int, input().split())
    s = 0
    for d in range(1, n + 1):
        if mu[d]:
            a = n // d + k - 1
            s += mu[d] * f[a] * g[k] % M * g[a - k]
    print(s % M)
