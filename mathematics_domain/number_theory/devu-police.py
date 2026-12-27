# HackerRank: Devu Vs Police
# https://www.hackerrank.com/challenges/devu-police/problem

import sys
P = [p for p in range(2, 3170) if all(p % d for d in range(2, int(p**.5) + 1))]
def phi(n):
    r = n
    for p in P:
        if p * p > n:
            break
        if n % p == 0:
            r -= r // p
            while n % p == 0:
                n //= p
    if n > 1:
        r -= r // n
    return r
D = list(map(int, sys.stdin.read().split()))
for t in range(D[0]):
    a, b, c, d, n = D[1 + 5 * t:6 + 5 * t]
    x = pow(a, b, n)
    if c < 2 or d * c.bit_length() < 200:
        e = 1 if d == 0 else c ** d if c > 1 else c
    else:
        f = phi(n)
        e = pow(c, d, f) + f
        while e < 64:
            e += f
    print(pow(x, e, n))
