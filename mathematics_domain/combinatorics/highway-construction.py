# HackerRank: Highway Construction
# https://www.hackerrank.com/challenges/highway-construction/problem

M = 10**9 + 9
S = 1010
F = [1] * S
for i in range(1, S):
    F[i] = F[i-1] * i % M
I = [pow(x, M-2, M) for x in F]

def power_sum(n, k):
    d = k + 1
    ys = [0] * (d + 1)
    for i in range(1, d + 1):
        ys[i] = (ys[i-1] + pow(i, k, M)) % M
    if n <= d:
        return ys[n]
    n %= M
    pre = [1] * (d + 2)
    for i in range(d + 1):
        pre[i+1] = pre[i] * (n - i) % M
    suf = 1
    r = 0
    for i in range(d, -1, -1):
        t = ys[i] * pre[i] % M * suf % M * I[i] % M * I[d-i]
        r += -t if (d - i) & 1 else t
        suf = suf * (n - i) % M
    return r % M

for _ in range(int(input())):
    n, k = map(int, input().split())
    print(0 if n <= 2 else (power_sum(n-1, k) - 1) % M)
