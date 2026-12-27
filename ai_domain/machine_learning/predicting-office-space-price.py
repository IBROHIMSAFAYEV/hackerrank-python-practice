# HackerRank: Polynomial Regression: Office Prices
# https://www.hackerrank.com/challenges/predicting-office-space-price/problem

import sys
# polynomial kernel ridge regression; degree and ridge chosen by closed-form leave-one-out error
d = sys.stdin.read().split()
f, n = int(d[0]), int(d[1])
p = 2
X, Y = [], []
for _ in range(n):
    X.append([float(v) for v in d[p:p + f]])
    Y.append(float(d[p + f]))
    p += f + 1
t = int(d[p]); p += 1
Q = []
for _ in range(t):
    Q.append([float(v) for v in d[p:p + f]])
    p += f
def inv(M):
    n = len(M)
    A = [M[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        q = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[q] = A[q], A[i]
        g = A[i][i]
        A[i] = [v / g for v in A[i]]
        for r in range(n):
            if r != i:
                g = A[r][i]
                if g:
                    A[r] = [a - g * b for a, b in zip(A[r], A[i])]
    return [r[n:] for r in A]
def ker(a, b, dg):
    return (1.0 + sum(x * y for x, y in zip(a, b))) ** dg
best = None
for dg in (1, 2, 3):
    K = [[ker(a, b, dg) for b in X] for a in X]
    for lam in (1e-6, 1e-4, 1e-2, 1e-1):
        M = [r[:] for r in K]
        for i in range(n):
            M[i][i] += lam
        try:
            I = inv(M)
        except ZeroDivisionError:
            continue
        al = [sum(a * b for a, b in zip(r, Y)) for r in I]
        e = sum((al[i] / I[i][i]) ** 2 for i in range(n) if I[i][i])
        if best is None or e < best[0]:
            best = (e, dg, al)
_, dg, al = best
for q in Q:
    print("%.2f" % sum(a * ker(q, x, dg) for a, x in zip(al, X)))
