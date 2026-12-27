# HackerRank: Period
# https://www.hackerrank.com/challenges/period/problem

from math import gcd
def fac(n):
    r = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            r[p] = r.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        r[n] = r.get(n, 0) + 1
    return r
def power(a, b, n, m):
    x, y = 1, 0
    while n:
        if n & 1:
            x, y = (x * a + 5 * y * b) % m, (x * b + y * a) % m
        a, b = (a * a + 5 * b * b) % m, 2 * a * b % m
        n >>= 1
    return x, y
for _ in range(int(input())):
    a, b, m = map(int, input().split())
    if gcd(a * a - 5 * b * b, m) != 1:
        print(-1)
        continue
    ex = {}
    for p, e in fac(m).items():
        cur = {p: 2 * e}
        for part in (p - 1, p + 1):
            for q, f in fac(part).items():
                cur[q] = cur.get(q, 0) + f
        for q, f in cur.items():
            if f > ex.get(q, 0):
                ex[q] = f
    n = 1
    for q, f in ex.items():
        n *= q ** f
    for q, f in ex.items():
        for _ in range(f):
            if power(a, b, n // q, m) == (1, 0):
                n //= q
            else:
                break
    print(n)
