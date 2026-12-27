# HackerRank: Day 7: Temperature Predictions
# https://www.hackerrank.com/challenges/temperature-predictions/problem

import sys, re
# ridge regression on monthly anomalies: the other variable plus neighbouring months
M = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
rows, miss = [], []
for l in sys.stdin.read().split("\n")[1:]:
    p = l.split()
    if len(p) < 4 or p[1][:3].lower() not in M:
        continue
    r = [None, None]
    for c in (0, 1):
        s = p[2 + c]
        if s.startswith("Missing"):
            miss.append((int(s.split("_")[1]), len(rows), c))
        else:
            q = re.match(r"-?\d+(\.\d+)?", s)
            r[c] = float(q.group()) if q else None
    rows.append((M.index(p[1][:3].lower()), r))
n = len(rows)
mean = []
for c in (0, 1):
    a = []
    allv = [r[c] for _, r in rows if r[c] is not None]
    for m in range(12):
        v = [r[c] for mm, r in rows if mm == m and r[c] is not None]
        a.append(sum(v) / len(v) if v else sum(allv) / len(allv))
    mean.append(a)
def an(i, c):
    if 0 <= i < n and rows[i][1][c] is not None:
        return rows[i][1][c] - mean[c][rows[i][0]]
    return 0.0
def feat(i, c):
    m = rows[i][0]
    x = an(i, 1 - c)
    f = [1.0, x, an(i - 1, c), an(i + 1, c), an(i - 1, 1 - c), an(i + 1, 1 - c),
         (an(i - 12, c) + an(i + 12, c)) / 2, sum(an(i + k, c) for k in range(-6, 7) if k) / 12]
    return f + [x if m == k else 0.0 for k in range(12)]
def solve(A, y):
    k = len(A)
    A = [r[:] + [b] for r, b in zip(A, y)]
    for i in range(k):
        q = max(range(i, k), key=lambda r: abs(A[r][i]))
        A[i], A[q] = A[q], A[i]
        for r in range(k):
            if r != i:
                g = A[r][i] / A[i][i]
                A[r] = [a - g * b for a, b in zip(A[r], A[i])]
    return [A[i][k] / A[i][i] for i in range(k)]
W = []
for c in (0, 1):
    F = [(feat(i, c), an(i, c)) for i in range(n) if rows[i][1][c] is not None and rows[i][1][1 - c] is not None]
    k = 20
    A = [[sum(f[a] * f[b] for f, _ in F) + (2.0 if a == b else 0.0) for b in range(k)] for a in range(k)]
    W.append(solve(A, [sum(f[a] * y for f, y in F) for a in range(k)]))
miss.sort()
for _, i, c in miss:
    print("%.1f" % (mean[c][rows[i][0]] + sum(a * b for a, b in zip(W[c], feat(i, c)))))
