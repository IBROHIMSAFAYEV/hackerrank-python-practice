# HackerRank: Connect The Country
# https://www.hackerrank.com/challenges/connect-the-country/problem

from fractions import Fraction
def comb(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r
n = int(input())
C = [None] * (n + 1)
D = {}
for k in range(1, n + 1):
    D = {}
    for j in range(1, k):
        c = comb(k - 1, j - 1)
        s = comb(k - j, 2)
        for e, a in C[j].items():
            D[e + s] = D.get(e + s, 0) + a * c
    C[k] = {e: -a for e, a in D.items()}
    t = comb(k, 2)
    C[k][t] = C[k].get(t, 0) + 1
M = comb(n, 2)
print(int(sum((Fraction(a * (M + 1), M - e + 1) for e, a in D.items()), Fraction(0))))
