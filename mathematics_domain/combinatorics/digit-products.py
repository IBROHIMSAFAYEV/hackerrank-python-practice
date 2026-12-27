# HackerRank: Digit Products
# https://www.hackerrank.com/challenges/digit-products/problem

import sys
from math import comb
M = 10**9+7
E2, E3 = 61, 39
W = 101
st = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (3, 0), (0, 2)]
ok = [(a, b) for a in range(E2) for b in range(E3) if 2**a*3**b <= 10**18]
# H[(a,b)][m]: strings of m digits from {1,2,3,4,6,8,9} with product 2^a 3^b
H = {}
for a, b in ok:
    pr = [H[(a-x, b-y)] for x, y in st[1:] if a >= x and b >= y]
    r = [1 if a == b == 0 else 0]
    for m in range(1, W+1):
        r.append((r[m-1] + sum(p[m-1] for p in pr)) % M)
    H[(a, b)] = r
CB = [[comb(n, k) % M for k in range(n+1)] for n in range(W+1)]
F = [None, (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (2, 0, 0, 0), (0, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1), (3, 0, 0, 0), (0, 2, 0, 0)]
def f(L, a, b, c, d):
    m = L-c-d
    if m < 0:
        return 0
    h = H[(a, b)][m]
    if not h:
        return 0
    return CB[L][c]*CB[L-c][d] % M*h % M
def cnt(X, e):
    # numbers with len(X) digits, <= X
    a, b, c, d = e
    L = len(X)
    t = 0
    for ch in X:
        L -= 1
        x = ord(ch)-48
        if x == 0:
            return t
        if a+b+c+d == 0:
            if x > 1:
                return t+1
            continue
        for y in range(1, x):
            p, q, r, s = F[y]
            if a >= p and b >= q and c >= r and d >= s:
                t += f(L, a-p, b-q, c-r, d-s)
        p, q, r, s = F[x]
        a -= p
        b -= q
        c -= r
        d -= s
        if a < 0 or b < 0 or c < 0 or d < 0:
            return t
    return t + (a+b+c+d == 0)
D = sys.stdin.read().split()
o = []
for i in range(int(D[0])):
    A, B, K = D[1+3*i:4+3*i]
    A = A.lstrip('0')
    B = B.lstrip('0')
    k = int(K)
    e = []
    for p in (2, 3, 5, 7):
        z = 0
        while k and k % p == 0:
            k //= p
            z += 1
        e.append(z)
    r = 0
    if k == 1:
        r = cnt(B, e) - cnt(A, e)
        for L in range(len(A), len(B)):
            r += f(L, *e)
        x = 1
        for ch in A:
            x *= int(ch)
        r += x == int(K)
    o.append('Case %d: %d' % (i+1, r % M))
print('\n'.join(o))
