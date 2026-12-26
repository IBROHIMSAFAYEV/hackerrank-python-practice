# HackerRank: Summing Pieces

M = 10**9 + 7
n = int(input())
a = list(map(int, input().split()))
w = [1] * n
for i in range(2, n):
    w[i] = w[i - 1] * 2 % M
P0 = [0] * n
P1 = [0] * n
p = q = 0
for i in range(n):
    q = (q + p) % M
    p = (p + w[i]) % M
    P0[i] = p
    P1[i] = q
r = 0
for i in range(n):
    j = n - 1 - i
    r = (r + a[i] * ((P1[i] + P0[i]) * P0[j] + P0[i] * P1[j])) % M
print(r)
