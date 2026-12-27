# HackerRank: Palindromes
# https://www.hackerrank.com/challenges/palindromes/problem

import sys
memo = {}
def canon(s):
    m = {}
    return tuple([m.setdefault(c, len(m)) for c in s])
def solve(s0):
    idx = {s0: 0}; st = [s0]; nb = []
    n = len(s0)
    i = 0
    while i < len(st):
        s = st[i]; i += 1
        row = []
        for a in range(n):
            for b in range(a + 1, n):
                l = list(s); l[a], l[b] = l[b], l[a]
                t = canon(l)
                if t not in idx:
                    idx[t] = len(st); st.append(t)
                row.append(idx[t])
        nb.append(row)
    N = len(st)
    w = n * (n - 1) / 2.0
    A = [[0.0] * (N + 1) for _ in range(N)]
    for i, s in enumerate(st):
        A[i][i] = 1.0
        if s != s[::-1]:
            A[i][N] = 1.0
            for j in nb[i]:
                A[i][j] -= 1 / w
    for c in range(N):
        p = max(range(c, N), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        R = A[c]; pv = R[c]
        for r in range(c + 1, N):
            f = A[r][c]
            if f:
                f /= pv
                A[r] = [x - f * y for x, y in zip(A[r], R)]
    e = [0.0] * N
    for c in range(N - 1, -1, -1):
        R = A[c]
        e[c] = (R[N] - sum(R[j] * e[j] for j in range(c + 1, N))) / R[c]
    for i, s in enumerate(st):
        memo[s] = e[i]
d = sys.stdin.read().split()
for s in d[1:1 + int(d[0])]:
    c = canon(s)
    if c not in memo:
        solve(c)
    print("%.4f" % abs(memo[c]))
