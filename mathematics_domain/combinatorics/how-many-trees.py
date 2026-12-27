# HackerRank: How Many Trees?
# https://www.hackerrank.com/challenges/how-many-trees/problem

M = 10**9 + 7
N, L = map(int, input().split())
F = [1] * (N + 1)
for i in range(1, N + 1):
    F[i] = F[i-1] * i % M
I = [1] * (N + 1)
I[N] = pow(F[N], M-2, M)
for i in range(N, 0, -1):
    I[i-1] = I[i] * i % M
n, k = N - 2, N - L
if k > n or k < 0:
    print(0)
elif k == 0:
    print(1 if n == 0 else 0)
else:
    s = 0
    for i in range(1, k + 1):
        t = pow(i, n, M) * I[i] % M * I[k-i]
        if (k - i) & 1:
            s -= t
        else:
            s += t
    if n == 0:
        s = 0
    print(s % M * F[N] % M * I[L] % M)
