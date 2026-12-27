# HackerRank: Academy Surveillance
# https://www.hackerrank.com/challenges/surveillance/problem

import sys
M = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
p2 = [1] * 1010
p3 = [1] * 1010
for i in range(1, 1010):
    p2[i] = p2[i-1] * 2 % M
    p3[i] = p3[i-1] * 3 % M
V = [0] * 1001
A = [None] * 1001
B = [None] * 1001
for n in range(3, 1001):
    q = [(n + 2 - k) // 3 for k in range(3)]
    w = [p3[x] for x in q]
    V[n] = (w[0] + w[1] + w[2] + w[0]*w[1] + w[0]*w[2] + w[1]*w[2]) % M
    # non-constant choices: all, and those which use one particular class
    A[n] = sum(p3[x] - 3 for x in q) % M
    B[n] = sum(p3[x] - 3 - p2[x] + 2 for x in q) % M
out = []
for i in range(d[0]):
    m, n = d[1+2*i], d[2+2*i]
    out.append((V[m] + V[n] - 36 + A[m]*A[n] - B[m]*B[n]) % M)
print("\n".join(map(str, out)))
