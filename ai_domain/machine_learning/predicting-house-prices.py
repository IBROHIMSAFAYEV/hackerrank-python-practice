# HackerRank: Day 6: Multiple Linear Regression: Predicting House Prices
# https://www.hackerrank.com/challenges/predicting-house-prices/problem

import sys
d = sys.stdin.read().split()
f, n = int(d[0]), int(d[1])
p = 2
rows = []
for _ in range(n):
    rows.append([1.0] + [float(v) for v in d[p:p + f + 1]])
    p += f + 1
k = f + 1
A = [[sum(r[i] * r[j] for r in rows) + (1e-9 if i == j else 0) for j in range(k)] + [sum(r[i] * r[-1] for r in rows)] for i in range(k)]
for i in range(k):
    q = max(range(i, k), key=lambda r: abs(A[r][i]))
    A[i], A[q] = A[q], A[i]
    for r in range(k):
        if r != i:
            g = A[r][i] / A[i][i]
            A[r] = [a - g * b for a, b in zip(A[r], A[i])]
w = [A[i][k] / A[i][i] for i in range(k)]
t = int(d[p]); p += 1
for _ in range(t):
    x = [1.0] + [float(v) for v in d[p:p + f]]
    p += f
    print("%.2f" % sum(a * b for a, b in zip(w, x)))
