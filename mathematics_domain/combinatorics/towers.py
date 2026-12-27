# HackerRank: Towers
# https://www.hackerrank.com/challenges/towers/problem

import sys
M = 10**9+7
d = list(map(int, sys.stdin.read().split()))
n = d[0]
h = set(d[2:2+d[1]])
Z = 15
A = [[0]*Z for _ in range(Z)]
for x in h:
    A[0][x-1] = 1
for i in range(1, Z):
    A[i][i-1] = 1
def mul(X, Y):
    T = list(zip(*Y))
    return [[sum(a*b for a, b in zip(r, c)) % M for c in T] for r in X]
v = [[1]] + [[0] for _ in range(Z-1)]
while n:
    if n & 1:
        v = mul(A, v)
    A = mul(A, A)
    n >>= 1
print(2*v[0][0] % M)
