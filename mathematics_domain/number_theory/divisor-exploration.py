# HackerRank: Divisor Exploration
# https://www.hackerrank.com/challenges/divisor-exploration/problem

import sys
M = 10**9 + 7
D = list(map(int, sys.stdin.read().split()))
N = max(D[1::2]) + max(D[2::2]) + 5
F = [1] * N
for i in range(1, N):
    F[i] = F[i - 1] * i % M
G = [1] * N
G[-1] = pow(F[-1], M - 2, M)
for i in range(N - 1, 0, -1):
    G[i - 1] = G[i] * i % M
H = [1] * N
for i in range(1, N):
    H[i] = H[i - 1] * 500000004 % M
o = []
for t in range(D[0]):
    m = D[1 + 2 * t]
    a = D[2 + 2 * t]
    o.append(F[a + m + 1] * G[a + 1] % M * F[a + m + 2] % M * G[a + 2] % M * H[m] % M)
print("\n".join(map(str, o)))
